# ========== MAPA UNIVERSAL CORREGIDO ==========
# ARCHIVO ÚNICO para: Plataforma del profesor, Celular, Computadora
# ESTUDIANTE: ANGHELY OJEDA - NRC: 27028

import plotly.graph_objects as go
import pandas as pd
import webbrowser
import os
from datetime import datetime

print("="*70)
print("🌍 CREANDO MAPA UNIVERSAL PARA ENTREGA FINAL")
print("="*70)

# ========== INFORMACIÓN COMPLETA DEL ESTUDIANTE ==========
datos_estudiante = {
    "nombre_completo": "ANGHELY OJEDA",
    "nrc": "27028", 
    "materia": "COMERCIO INTERNACIONAL",
    "fecha_entrega": datetime.now().strftime("%d de %B de %Y"),
    "universidad": "FACULTAD DE CIENCIAS ECONÓMICAS"
}

# ========== DATOS COMERCIALES COMPLETOS ==========
datos_comerciales = pd.DataFrame({
    'exportador': ['USA', 'China', 'Alemania', 'Japón', 'Reino Unido', 
                   'Francia', 'Canadá', 'Corea del Sur', 'Italia', 'México',
                   'Brasil', 'India', 'Rusia', 'Australia', 'Ecuador',
                   'Colombia', 'Chile', 'Argentina', 'Perú', 'España'],
    
    'importador': ['China', 'USA', 'USA', 'USA', 'USA', 'Alemania',
                   'USA', 'China', 'Alemania', 'USA', 'China', 'USA',
                   'China', 'China', 'USA', 'USA', 'China', 'Brasil',
                   'China', 'Francia'],
    
    'valor_usd': [579.7, 562.7, 205.8, 143.2, 121.6, 118.4, 400.3,
                  162.5, 67.5, 419.2, 99.4, 87.4, 69.8, 134.2, 32.8,
                  45.3, 42.1, 39.8, 28.5, 78.9],
    
    'producto_principal': ['💻 Tecnología', '📱 Electrónica', '🚗 Automóviles',
                          '🚙 Vehículos', '🏦 Servicios', '✈️ Aeronáutica',
                          '🛢️ Petróleo', '🔌 Semiconductores', '👔 Moda',
                          '🏭 Manufactura', '🌱 Soja', '💾 Software',
                          '⛽ Gas Natural', '🔋 Minerales', '🍌 Banano',
                          '☕ Café', '🔧 Cobre', '🌽 Soja', '🥑 Aguacate',
                          '🏨 Turismo']
})

# ========== COORDENADAS DE PAÍSES ==========
coordenadas = {
    'USA': [39.8283, -98.5795],
    'China': [35.8617, 104.1954],
    'Alemania': [51.1657, 10.4515],
    'Japón': [36.2048, 138.2529],
    'Reino Unido': [55.3781, -3.4360],
    'Francia': [46.6034, 1.8883],
    'Canadá': [56.1304, -106.3468],
    'México': [23.6345, -102.5528],
    'Brasil': [-14.2350, -51.9253],
    'India': [20.5937, 78.9629],
    'Rusia': [61.5240, 105.3188],
    'Australia': [-25.2744, 133.7751],
    'Ecuador': [-1.8312, -78.1834],
    'Colombia': [4.5709, -74.2973],
    'Chile': [-35.6751, -71.5430],
    'Argentina': [-38.4161, -63.6167],
    'Perú': [-9.1900, -75.0152],
    'España': [40.4637, -3.7492],
    'Italia': [41.8719, 12.5674],
    'Corea del Sur': [35.9078, 127.7669]
}

print(f"📊 Datos cargados: {len(datos_comerciales)} flujos comerciales")
print(f"🌎 {len(coordenadas)} países incluidos")

# ========== CREAR MAPA INTERACTIVO ==========
fig = go.Figure()

# 1. AGREGAR FLUJOS COMERCIALES (muy visibles)
for idx, fila in datos_comerciales.iterrows():
    if fila['exportador'] in coordenadas and fila['importador'] in coordenadas:
        # Determinar color y grosor
        if fila['exportador'] == 'Ecuador' or fila['importador'] == 'Ecuador':
            color_linea = '#FF0000'  # Rojo brillante para Ecuador
            grosor = max(8, fila['valor_usd'] / 20)
        elif fila['valor_usd'] > 300:
            color_linea = '#FF4500'  # Naranja fuerte
            grosor = max(6, fila['valor_usd'] / 40)
        else:
            color_linea = '#1E90FF'  # Azul
            grosor = max(4, fila['valor_usd'] / 60)
        
        # Línea del flujo
        fig.add_trace(go.Scattergeo(
            lon=[coordenadas[fila['exportador']][1], coordenadas[fila['importador']][1]],
            lat=[coordenadas[fila['exportador']][0], coordenadas[fila['importador']][0]],
            mode='lines',
            line=dict(width=grosor, color=color_linea),
            opacity=0.85,
            hoverinfo='text',
            text=(
                f"<b>🏭 {fila['exportador']} → {fila['importador']}</b><br>"
                f"💰 <b>Valor:</b> ${fila['valor_usd']} mil millones USD<br>"
                f"📦 <b>Producto:</b> {fila['producto_principal']}<br><br>"
                f"<i>Estudiante: {datos_estudiante['nombre_completo']} - NRC: {datos_estudiante['nrc']}</i>"
            ),
            hoverlabel=dict(
                bgcolor='white',
                bordercolor=color_linea,
                font_size=14,
                font_family='Arial',
                align='left'
            ),
            showlegend=False
        ))

# 2. AGREGAR PUNTOS DE PAÍSES
for pais, coord in coordenadas.items():
    # Calcular importancia comercial
    exportaciones = len(datos_comerciales[datos_comerciales['exportador'] == pais])
    importaciones = len(datos_comerciales[datos_comerciales['importador'] == pais])
    total = exportaciones + importaciones
    
    # Determinar tamaño y color
    if pais == 'Ecuador':
        tamaño = 28
        color = '#FF0000'  # Rojo
        borde = '#FFFFFF'
        texto = f"<b>🇪🇨 {pais}</b><br>Flujos comerciales: {total}"
    elif total >= 5:
        tamaño = 24
        color = '#003366'  # Azul oscuro
        borde = '#FFFFFF'
        texto = f"<b>🌟 {pais}</b><br>Flujos: {total} (Potencia)"
    elif total >= 2:
        tamaño = 20
        color = '#1E90FF'  # Azul
        borde = '#FFFFFF'
        texto = f"<b>{pais}</b><br>Flujos: {total}"
    else:
        tamaño = 16
        color = '#87CEEB'  # Azul claro
        borde = '#CCCCCC'
        texto = f"{pais}<br>Flujos: {total}"
    
    fig.add_trace(go.Scattergeo(
        lon=[coord[1]],
        lat=[coord[0]],
        mode='markers',
        marker=dict(
            size=tamaño,
            color=color,
            line=dict(width=2, color=borde),
            symbol='circle',
            opacity=0.9
        ),
        hoverinfo='text',
        text=texto,
        hoverlabel=dict(
            bgcolor=color,
            font_size=12,
            font_color='white'
        ),
        showlegend=False
    ))

# ========== CONFIGURACIÓN FINAL UNIVERSAL ==========
fig.update_layout(
    # TÍTULO PROFESIONAL
    title=dict(
        text=(
            f"<span style='font-size:26px; font-weight:bold; color:#003366'>"
            f"📊 INFORME DE COMERCIO INTERNACIONAL"
            f"</span><br>"
            f"<span style='font-size:18px; color:#666666'>"
            f"Estudiante: {datos_estudiante['nombre_completo']} | NRC: {datos_estudiante['nrc']}"
            f"</span><br>"
            f"<span style='font-size:16px; color:#888888'>"
            f"{datos_estudiante['materia']} | {datos_estudiante['fecha_entrega']}"
            f"</span>"
        ),
        x=0.5,
        xanchor='center',
        y=0.97,
        font=dict(family="Arial, sans-serif")
    ),
    
    # CONFIGURACIÓN GEOGRÁFICA
    geo=dict(
        showframe=True,
        showcoastlines=True,
        showcountries=True,
        countrycolor='rgba(180, 180, 180, 0.4)',
        coastlinecolor='rgba(120, 120, 120, 0.8)',
        landcolor='rgba(240, 240, 240, 0.4)',
        oceancolor='rgba(200, 220, 255, 0.2)',
        projection_type='natural earth',
        projection_scale=1.1,
        center=dict(lat=20, lon=-60),
        lataxis_range=[-60, 80],
        lonaxis_range=[-180, 180]
    ),
    
    # CONFIGURACIÓN DE INTERACTIVIDAD (funciona en TODOS lados)
    hovermode='closest',
    hoverdistance=100,
    dragmode='pan',
    
    # TAMAÑO Y DISEÑO
    height=800,
    width=1200,
    margin=dict(l=0, r=0, t=120, b=50),
    paper_bgcolor='rgba(245, 248, 250, 0.9)',
    
    # BARRA DE HERRAMIENTAS COMPLETA
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.02,
            y=1.12,
            buttons=[
                dict(
                    label="🌍 Ver Todo",
                    method="relayout",
                    args=[{"geo.projection_scale": 1.1}]
                ),
                dict(
                    label="🔍 Zoom América",
                    method="relayout",
                    args=[{"geo.center.lon": -80, "geo.center.lat": 15, "geo.projection_scale": 2}]
                ),
                dict(
                    label="🔍 Zoom Europa",
                    method="relayout",
                    args=[{"geo.center.lon": 10, "geo.center.lat": 50, "geo.projection_scale": 3}]
                ),
                dict(
                    label="🔍 Zoom Asia",
                    method="relayout",
                    args=[{"geo.center.lon": 100, "geo.center.lat": 30, "geo.projection_scale": 2}]
                )
            ]
        )
    ],
    
    # ANOTACIONES INFORMATIVAS
    annotations=[
        # Información del estudiante (siempre visible)
        dict(
            x=0.02, y=0.02,
            xref="paper", yref="paper",
            text=(
                f"<b>ESTUDIANTE:</b> {datos_estudiante['nombre_completo']}<br>"
                f"<b>NRC:</b> {datos_estudiante['nrc']}<br>"
                f"<b>FECHA:</b> {datos_estudiante['fecha_entrega']}"
            ),
            showarrow=False,
            font=dict(size=12, color="#003366"),
            align="left",
            bgcolor="rgba(255, 255, 255, 0.9)",
            bordercolor="#003366",
            borderwidth=2,
            borderpad=10
        ),
        
        # Instrucciones de uso
        dict(
            x=0.5, y=0.02,
            xref="paper", yref="paper",
            text=(
                "<b>INSTRUCCIONES:</b> "
                "Pase el mouse sobre <b>las líneas coloreadas</b> para ver detalles | "
                "<b>Zoom:</b> Rueda del mouse | "
                "<b>Mover:</b> Click y arrastrar | "
                "<b>Botones:</b> Arriba a la izquierda para vistas predefinidas"
            ),
            showarrow=False,
            font=dict(size=11, color="#666666"),
            align="center",
            bgcolor="rgba(240, 240, 240, 0.8)",
            borderpad=8
        ),
        
        # Leyenda visual simplificada
        dict(
            x=0.98, y=0.95,
            xref="paper", yref="paper",
            text=(
                "<b>📋 LEYENDA RÁPIDA</b><br>"
                "🔴 <b>Rojo brillante:</b> Flujos de Ecuador<br>"
                "🟠 <b>Naranja:</b> Flujos grandes (>$300B)<br>"
                "🔵 <b>Azul:</b> Flujos regulares<br>"
                "🌟 <b>Estrella:</b> Potencia comercial"
            ),
            showarrow=False,
            font=dict(size=11, color="#333333"),
            align="right",
            bgcolor="rgba(255, 255, 255, 0.85)",
            bordercolor="#CCCCCC",
            borderwidth=1,
            borderpad=10
        )
    ]
)

print("✅ Mapa configurado profesionalmente")

# ========== CREAR ARCHIVO HTML UNIVERSAL ==========
# Nombre profesional para entrega
nombre_archivo = f"INFORME_COMERCIO_INTERNACIONAL_{datos_estudiante['nombre_completo'].replace(' ', '_')}.html"

print(f"\n💾 Creando archivo universal: {nombre_archivo}")

# Usar write_html con TODAS las opciones para compatibilidad universal
fig.write_html(
    nombre_archivo,
    include_plotlyjs=True,        # INCLUYE TODO en un archivo
    full_html=True,               # HTML completo
    auto_open=True,               # Abre automáticamente
    config={
        'scrollZoom': True,       # Zoom con rueda/mouse
        'displayModeBar': True,   # Barra de herramientas visible
        'displaylogo': False,     # Sin logo de Plotly
        'responsive': True,       # Se adapta a cualquier pantalla
        'toImageButtonOptions': {
            'format': 'png',      # Puede guardar como imagen
            'filename': 'mapa_comercial',
            'height': 800,
            'width': 1200,
            'scale': 2
        }
    },
    default_width='100%',         # Ancho responsive
    default_height='85vh'         # Alto responsive (85% de la pantalla)
)

print("✅ Archivo HTML creado exitosamente")

# ========== MENSAJE FINAL COMPLETO ==========
print("\n" + "="*80)
print("🎓 ¡TAREA UNIVERSAL LISTA PARA ENTREGAR!")
print("="*80)

print(f"\n📋 INFORMACIÓN DEL PROYECTO:")
print(f"   👩‍🎓 Estudiante: {datos_estudiante['nombre_completo']}")
print(f"   📚 NRC: {datos_estudiante['nrc']}")
print(f"   📅 Fecha: {datos_estudiante['fecha_entrega']}")
print(f"   📊 Flujos analizados: {len(datos_comerciales)}")
print(f"   🌎 Países incluidos: {len(coordenadas)}")

print(f"\n📁 ARCHIVO GENERADO (en tu Escritorio):")
print(f"   📄 {nombre_archivo} - INFORME COMPLETO (ENTREGAR ESTE)")

print("\n✅ CARACTERÍSTICAS DEL ARCHIVO:")
print("   • 📱 FUNCIONA EN PLATAFORMAS EDUCATIVAS")
print("   • 📲 COMPATIBLE CON CELULARES")
print("   • 💻 OPTIMO PARA COMPUTADORAS")
print("   • 🖨️  PUEDE GUARDARSE COMO IMAGEN")
print("   • 🌐 NO NECESITA INTERNET")
print("   • 🎯 TU NOMBRE Y NRC SIEMPRE VISIBLES")

print("\n📤 CÓMO ENTREGAR EN LA PLATAFORMA:")
print("   1. 📎 Busca 'Adjuntar archivo' o 'Subir tarea'")
print("   2. 📂 Selecciona: '{nombre_archivo}'")
print("   3. ✅ Espera a que se suba completamente")
print("   4. 🚀 Envía la tarea")

print("\n🔍 PARA VERIFICAR ANTES DE ENTREGAR:")
print("   1. Abre el archivo HTML en tu navegador")
print("   2. Pasa el mouse sobre las líneas")
print("   3. Verifica que aparezca tu nombre y NRC")
print("   4. Prueba los botones de zoom")

print("\n" + "="*80)
print("✅ ¡TODO LISTO! El mapa se ha abierto en tu navegador.")
print("="*80)