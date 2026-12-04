from dash import Dash, dcc, html, Input, Output
from graficas import cargar, crear_graficas

app = Dash(__name__)
graficas = crear_graficas(cargar())
app.title = 'Atlas del café | CQI'
app.layout = html.Main([
    html.H1('Atlas del café', style={'marginBottom':'4px'}),
    dcc.Markdown('**Ernesto Solís Ramírez · Omar López** | Coffee Quality Institute — mayo 2023'),
    html.Label('Selecciona una visualización', htmlFor='selector'),
    dcc.Dropdown(id='selector', options=[{'label':f'{k}. {v[0]}','value':k} for k,v in graficas.items()], value='1', clearable=False),
    html.Section([html.H2(id='titulo'), dcc.Graph(id='grafica', config={'displaylogo':False,'responsive':True}), dcc.Markdown(id='descripcion')], style={'background':'#FAF7F2','padding':'24px','borderRadius':'12px','marginTop':'24px'}),
    dcc.Markdown('[Fuente de datos: Kaggle](https://www.kaggle.com/datasets/fatihb/coffee-quality-data-cqi)')
], style={'maxWidth':'1100px','margin':'auto','padding':'30px','fontFamily':'Arial, sans-serif','color':'#4B2E20'})

@app.callback(Output('grafica','figure'), Output('descripcion','children'), Output('titulo','children'), Input('selector','value'))
def actualizar(clave):
    titulo, figura, descripcion = graficas[clave]
    return figura, '### Interpretación\n'+descripcion, titulo

if __name__ == '__main__':
    app.run(debug=False)
