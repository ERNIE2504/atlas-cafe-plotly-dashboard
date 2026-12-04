from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

MONO = ['#4B2E20','#795038','#A47148','#C89B6D','#E9D5BA']
COMP = ['#A47148','#487BA4']
TRI = ['#A47148','#7148A4','#48A471']
SENSOR = ['Aroma','Flavor','Aftertaste','Acidity','Body','Balance','Overall']
SCORE = 'Total Cup Points'
COUNTRY = 'Country of Origin'
METHOD = 'Processing Method'

def cargar(ruta=None):
    ruta = ruta or Path(__file__).parent / 'data' / 'df_arabica_clean.csv'
    df = pd.read_csv(ruta)
    df.columns = df.columns.str.strip()
    for c in SENSOR + [SCORE]:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    for c in [COUNTRY, METHOD]:
        df[c] = df[c].fillna('Sin registro').astype(str).str.strip().replace('', 'Sin registro')
    return df.dropna(subset=[SCORE]).copy()

def crear_graficas(df):
    resultados = {}
    def agregar(i, titulo, fig, descripcion):
        fig.update_layout(title=titulo, template='plotly_white', paper_bgcolor='#FAF7F2', plot_bgcolor='#FAF7F2', font=dict(color='#4B2E20', family='Arial'), margin=dict(l=55,r=35,t=75,b=65), height=520, legend_title_text='', hoverlabel=dict(bgcolor='white'))
        resultados[str(i)] = (titulo, fig, descripcion)
    s = df[SCORE]
    f = px.histogram(df,x=SCORE,nbins=20,marginal='rug',color_discrete_sequence=[MONO[2]],labels={SCORE:'Puntuación total'})
    f.add_vline(x=s.mean(),line_dash='dash',line_color=COMP[1],annotation_text='Media')
    agregar(1,'Distribución de la calidad',f,f'El histograma muestra la frecuencia de puntuaciones; el rug identifica cada lote. La media es {s.mean():.2f}, la mediana {s.median():.2f} y el rango {s.min():.2f}–{s.max():.2f}. La línea facilita comparar los lotes con el promedio.')
    counts=df[COUNTRY].value_counts(); top=counts.head(10)
    a=top.rename_axis(COUNTRY).reset_index(name='Lotes').sort_values('Lotes')
    f=px.bar(a,x='Lotes',y=COUNTRY,orientation='h',color='Lotes',color_continuous_scale=MONO[::-1],text='Lotes')
    agregar(2,'Países con más lotes evaluados',f,f'{top.index[0]} aporta {top.iloc[0]} lotes de los {len(df)} analizados. La representación desigual limita las comparaciones entre países; no mide producción mundial.')
    paises=counts[counts>=5].drop(index='Sin registro',errors='ignore').head(8).index
    d=df[df[COUNTRY].isin(paises)]; med=d.groupby(COUNTRY)[SCORE].median().sort_values(ascending=False)
    f=px.box(d,x=COUNTRY,y=SCORE,points='outliers',color_discrete_sequence=[MONO[2]],category_orders={COUNTRY:med.index.tolist()},hover_data=[METHOD]); f.update_xaxes(tickangle=-30)
    agregar(3,'Calidad por país de origen',f,f'Se comparan medianas y dispersión de hasta ocho países con al menos cinco lotes. {med.index[0]} tiene la mediana más alta ({med.iloc[0]:.2f}) entre los mostrados. El resultado describe la muestra, no una superioridad nacional.')
    met=df[METHOD].value_counts().drop(index='Sin registro',errors='ignore').head(3).index
    d=df[df[METHOD].isin(met)]; m=d.groupby(METHOD)[SCORE].median().sort_values(ascending=False)
    f=px.violin(d,x=METHOD,y=SCORE,color=METHOD,box=True,points='all',color_discrete_sequence=TRI,hover_data=[COUNTRY]); f.update_xaxes(tickangle=-15)
    agregar(4,'Distribución por método de procesamiento',f,f'Los violines comparan los tres métodos más frecuentes. {m.index[0]} registra la mediana más alta ({m.iloc[0]:.2f}) entre ellos. Las diferencias pueden depender también del origen y otros factores.')
    d=df.dropna(subset=['Aroma','Flavor']); r=d['Aroma'].corr(d['Flavor'])
    f=px.scatter(d,x='Aroma',y='Flavor',color=SCORE,color_continuous_scale=[COMP[1],'#F5EBDD',COMP[0]],hover_data=[COUNTRY,METHOD],marginal_x='rug',marginal_y='rug')
    agregar(5,'Relación entre aroma y sabor',f,f'Cada punto representa un lote. La correlación de Pearson es {r:.2f}; el color indica la puntuación total. La relación observada no demuestra causalidad y ambos atributos contribuyen a la puntuación.')
    corr=df[SENSOR].corr(); mask=corr.where(~__import__('numpy').eye(len(SENSOR),dtype=bool)); pair=mask.stack().abs().idxmax()
    f=go.Figure(go.Heatmap(z=corr.values,x=SENSOR,y=SENSOR,zmin=-1,zmax=1,colorscale=[[0,COMP[1]],[.5,'#FFFFFF'],[1,COMP[0]]],hovertemplate='%{y} / %{x}: %{z:.2f}<extra></extra>'))
    for i,y in enumerate(SENSOR):
        for j,x in enumerate(SENSOR): f.add_annotation(x=x,y=y,text=f'{corr.iloc[i,j]:.2f}',showarrow=False,font=dict(size=11))
    agregar(6,'Correlación de atributos sensoriales',f,f'El mapa de calor muestra correlaciones de Pearson. La asociación de mayor magnitud fuera de la diagonal es {pair[0]}–{pair[1]} ({corr.loc[pair[0],pair[1]]:.2f}). Esto ayuda a detectar atributos relacionados, sin implicar causalidad.')
    avg=df[SENSOR].mean().sort_values(); f=go.Figure(go.Scatter(x=avg.values,y=avg.index,mode='markers+text',marker=dict(size=15,color=MONO[2]),text=[f'{v:.2f}' for v in avg],textposition='middle right')); f.update_xaxes(range=[min(avg)-.2,max(avg)+.3],title='Media (escala ampliada)')
    agregar(7,'Perfil promedio de atributos',f,f'{avg.index[-1]} presenta la media más alta ({avg.iloc[-1]:.2f}) y {avg.index[0]} la menor ({avg.iloc[0]:.2f}). El eje ampliado facilita observar diferencias pequeñas; no representa una escala desde cero.')
    d=df[df[METHOD].isin(met)]; t=d.groupby(METHOD)[SENSOR].mean(); f=go.Figure()
    for i,(name,row) in enumerate(t.iterrows()): f.add_trace(go.Scatterpolar(r=row.tolist()+[row.iloc[0]],theta=SENSOR+[SENSOR[0]],name=name,line=dict(color=TRI[i]),mode='lines+markers'))
    f.update_layout(polar=dict(radialaxis=dict(range=[0,10],visible=True)))
    spread=(t.max()-t.min()).idxmax()
    agregar(8,'Perfil sensorial por procesamiento',f,f'El radar compara los promedios de los tres métodos más frecuentes en escala de 0 a 10. {spread} presenta la mayor diferencia entre sus medias. Las líneas permiten comparar perfiles sin confundirlos con volúmenes de producción.')
    d=df.assign(Origen=df[COUNTRY].where(df[COUNTRY].isin(top.index),'Otros'),Proceso=df[METHOD].where(df[METHOD].isin(met),'Otros / sin registro')); a=d.groupby(['Origen','Proceso']).size().reset_index(name='Lotes')
    f=px.treemap(a,path=['Origen','Proceso'],values='Lotes',color='Lotes',color_continuous_scale=MONO[::-1]); f.update_traces(hovertemplate='%{label}: %{value} lotes<extra></extra>')
    agregar(9,'Composición de la muestra por origen y proceso',f,f'El tamaño de cada rectángulo representa la cantidad de lotes. {top.index[0]} es el origen individual más frecuente ({top.iloc[0]} lotes). Los orígenes menos frecuentes se agrupan en Otros para facilitar la lectura.')
    d=df.dropna(subset=['Acidity','Body','Balance']); f=px.scatter_3d(d,x='Acidity',y='Body',z='Balance',color=SCORE,color_continuous_scale=[COMP[1],'#F5EBDD',COMP[0]],hover_data=[COUNTRY,METHOD]); f.update_traces(marker=dict(size=4,opacity=.8))
    agregar(10,'Relación tridimensional de atributos',f,f'La nube 3D permite explorar acidez, cuerpo y balance simultáneamente en {len(d)} lotes. La correlación entre acidez y balance es {d.Acidity.corr(d.Balance):.2f}. Se puede rotar la vista para explorar agrupaciones; el color representa calidad total.')
    return resultados
