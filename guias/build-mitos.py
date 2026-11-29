import re, html
tpl = open('/home/claude/ciencia-en-el-plato-reels/guias/plantilla-guia.html', encoding='utf-8').read()
css = tpl.split('</style>')[0] + """
.mrow{display:flex;gap:7mm;padding:3.6mm 0;border-bottom:1px solid #E7E1D3}
.mrow .n{font-family:Head;color:#D9432F;font-size:13pt;min-width:10mm;line-height:1.2}
.mrow .q{font-family:Ser;font-style:italic;font-weight:600;font-size:13.5pt;color:#1E2A26;line-height:1.2;margin-bottom:1.6mm}
.mrow .q:before{content:"Mito · ";font-family:Inter;font-style:normal;font-weight:700;font-size:6.8pt;letter-spacing:.28em;text-transform:uppercase;color:#D9432F;vertical-align:2pt}
.mrow p{margin:0;font-size:9.8pt;line-height:1.5}
.mrow .s{font-size:7.6pt;letter-spacing:.06em;color:#8B958F;margin-top:1.4mm}
.mrow .s a{color:#5D6B64;text-decoration:none;border-bottom:1px solid #FFC23D}
.toc{display:grid;grid-template-columns:1fr 1fr;gap:4mm 8mm;margin-top:8mm}
.toc div{border-top:1px solid #33463D;padding-top:3mm;font-size:10pt;color:#C9D3CD}
.toc b{font-family:Head;font-weight:400;color:#FFC23D;margin-right:3mm}
</style></head><body>
"""
T = "Los 30 mitos de la comida"
N = 8
AV = "file:///home/claude/avatar/cuchara-de-ciencia-perfil.png"
def hdr(i): return f'<div class="hdr"><span>Cuchara de Ciencia</span><span>{T}</span><span>Pág {i:02d} / {N:02d}</span></div>'
def ftr(mid): return f'<div class="ftr"><span>Cuchara de Ciencia</span><span>{mid}</span><span>@cucharadeciencia</span></div>'

blocks = [
 ("Comer y engordar","Comer y <em>engordar</em>.","Lo que decide si engordas es el balance del día, no la hora ni el orden de los platos.",[
  ("El desayuno es la comida más importante del día","En un ensayo de 6 semanas, quien se saltaba el desayuno no engordó más: compensó comiendo algo más tarde. Quien desayunaba, eso sí, se movía más por la mañana.","Betts et al., Am J Clin Nutr 2014 (Bath Breakfast Project)","https://pmc.ncbi.nlm.nih.gov/articles/PMC4095658"),
  ("Comer cada 3 horas acelera el metabolismo","Con las mismas calorías, 6 tomas al día no hicieron perder más peso que 3 comidas en 8 semanas.","Cameron et al., Br J Nutr 2010","https://pubmed.ncbi.nlm.nih.gov/19943985/"),
  ("Los frutos secos engordan","Un puñado de almendras (28 g) aporta unas 129 kcal, no las 170 que dice la etiqueta: parte de su grasa no llega a absorberse.","Novotny et al., Am J Clin Nutr 2012","https://pubmed.ncbi.nlm.nih.gov/22760558/"),
  ("La fruta después de comer engorda","Una pieza de fruta tiene las mismas calorías a las 10 que a las 15. El orden de los platos no cambia lo que absorbes.","Fisiología de la digestión",None),
  ("Beber agua en las comidas engorda","El agua tiene 0 kcal. Si acaso, beber durante la comida ayuda a sentirte lleno antes.","Fisiología básica",None),
  ("Los hidratos por la noche engordan","No hay una hora mágica: el peso depende del total que comes en el día. Cenar ligero ayuda a algunos a dormir mejor, nada más.","Balance energético",None)]),
 ("Proteína, huevos y lácteos","Proteína, huevos y <em>lácteos</em>.","Casi todos estos mitos salen de aplicar a gente sana lo que se vio en personas enfermas o en animales.",[
  ("El cuerpo solo aprovecha 30 g de proteína por comida","Tras entrenar, 100 g de proteína dieron una respuesta muscular mayor y más larga (más de 12 horas) que 25 g.","Trommelen et al., Cell Rep Med 2023","https://pubmed.ncbi.nlm.nih.gov/38118410/"),
  ("Mucha proteína daña los riñones","En adultos sanos, 28 estudios con 1.358 personas no mostraron peor función renal con dietas altas en proteína. Con enfermedad renal, manda tu médico.","Devries et al., J Nutr 2018","https://news.mcmaster.ca/myth-busted-researchers-show-that-a-high-protein-diet-does-not-affect-kidney-function/"),
  ("El huevo sube el colesterol","Las guías de EE. UU. quitaron en 2015 el límite de 300 mg de colesterol al día por falta de pruebas. El problema suele ser lo que acompaña al huevo.","Dietary Guidelines for Americans 2015-2020","https://pubmed.ncbi.nlm.nih.gov/29914176/"),
  ("La soja feminiza a los hombres","Un metaanálisis de 41 estudios no encontró cambios en testosterona ni estrógenos, con ninguna dosis ni duración.","Reed et al., Reprod Toxicol 2021","https://pubmed.ncbi.nlm.nih.gov/33383165/"),
  ("La leche produce mocos","Con 60 voluntarios resfriados, beber más leche no aumentó la mucosidad ni la congestión.","Pinnock et al., Am Rev Respir Dis 1990","https://pubmed.ncbi.nlm.nih.gov/2154152/"),
  ("La proteína vegetal es incompleta","Legumbres y cereales se complementan a lo largo del día. No hace falta juntarlos en el mismo plato.","Consenso en nutrición vegetal",None)]),
 ("Bebidas","Lo que <em>bebes</em>.","Lo que bebes cuenta, pero no siempre como te lo han contado.",[
  ("El café deshidrata","En 50 bebedores habituales, 4 cafés al día hidrataron igual que el agua.","Killer et al., PLOS ONE 2014","https://pmc.ncbi.nlm.nih.gov/articles/PMC3886980"),
  ("Hay que beber 8 vasos de agua al día","La EFSA habla de 2 L (mujeres) y 2,5 L (hombres) de agua total al día, contando la de la comida y la de otras bebidas.","EFSA, valores de referencia de agua, 2010","https://core.ac.uk/download/13780775.pdf"),
  ("Una copa de vino al día es buena","Para la OMS no existe un nivel de alcohol seguro: el riesgo de cáncer empieza con la primera copa.","OMS, Lancet Public Health 2023","https://pmc.ncbi.nlm.nih.gov/articles/PMC9831798/"),
  ("Lo light con edulcorantes ayuda a adelgazar","La OMS desaconseja usarlos para controlar el peso: a largo plazo no reducen la grasa corporal. Eso no significa que sean tóxicos.","OMS, guía sobre edulcorantes 2023","https://www.who.int/news/item/15-05-2023-who-advises-not-to-use-non-sugar-sweeteners-for-weight-control-in-newly-released-guideline"),
  ("Un zumo natural es como comer fruta","Al exprimirla se pierde la fibra y el azúcar queda libre. La OMS cuenta el de los zumos como azúcar que hay que limitar.","OMS, guía de azúcares",None),
  ("La vitamina C previene los resfriados","Tomarla a diario no redujo cuántos resfriados tiene la población general (29 ensayos, 11.306 personas). Solo los acortó un poco.","Hemilä y Chalker, Cochrane 2013","https://www.cochrane.org/CD000980/vitamin-c-preventing-and-treating-common-cold")]),
 ("Productos del súper","Lo que dice el <em>envase</em>.","El envase vende salud; la lista de ingredientes cuenta otra cosa.",[
  ("La sal rosa es más sana","Tiene algo más de minerales, pero harían falta más de 30 g al día (unas 6 cucharaditas) para que contaran. Algunas muestras llevaban plomo.","Fayet-Moore et al., Foods 2020","https://pmc.ncbi.nlm.nih.gov/articles/PMC7603209"),
  ("Lo congelado tiene menos nutrientes","En la mayoría de comparaciones no hubo diferencias. Cuando las hubo, el congelado ganó a lo fresco tras 5 días en la nevera.","Li et al., J Food Compos Anal 2017","https://agris.fao.org/search/es/records/65df460263b8185d9cabee39"),
  ("Si pone integral, es integral","En España solo el pan «100 % integral» o «integral» lleva toda la harina integral. Si no, la etiqueta tiene que decir el porcentaje.","Real Decreto 308/2019 (norma de calidad del pan)","https://www.aesan.gob.es/AECOSAN/web/noticias_y_actualizaciones/noticias/2019/norma_pan.htm"),
  ("El azúcar moreno es más sano","Es sacarosa con un poco de melaza: mismas calorías y mismo efecto. Cuenta igual como azúcar añadido.","Composición del alimento",None),
  ("Sin gluten es más sano","Solo hace falta si eres celíaco o sensible al gluten. Muchos productos sin gluten llevan más azúcar o grasa para compensar la textura.","Consenso clínico",None),
  ("El microondas destruye los nutrientes","Cocina en poco tiempo y con poca agua, justo lo que mejor conserva las vitaminas. Hervir las pierde más.","Química de los alimentos",None)]),
 ("Detox y cuerpo","El <em>detox</em> que ya haces.","Tu hígado y tus riñones ya hacen el detox gratis, todos los días.",[
  ("Las dietas detox limpian el cuerpo","No hay ensayos que demuestren que eliminen toxinas ni que adelgacen. Algunas tienen riesgos por los laxantes y diuréticos.","Klein y Kiat, J Hum Nutr Diet 2015","https://pubmed.ncbi.nlm.nih.gov/25522674/"),
  ("La dieta alcalina previene el cáncer","Una revisión de 8.278 citas solo encontró un estudio válido, y no mostró relación. Promoverla contra el cáncer no está justificado.","Fenton y Huang, BMJ Open 2016","https://pmc.ncbi.nlm.nih.gov/articles/PMC4916623"),
  ("Sudar elimina toxinas","Por el sudor sale en torno al 0,02 % de los contaminantes que ingieres al día. Sudas para enfriarte.","Imbeault et al., 2018","https://www.nationalgeographic.com/science/article/sweating-toxins-myth-detox-facts-saunas-pollutants-science"),
  ("Con abdominales quemas la tripa","6 semanas de abdominales, 5 días por semana, no redujeron ni la grasa ni el perímetro de la cintura.","Vispute et al., J Strength Cond Res 2011","https://thedailycougar.com/?p=138411"),
  ("Los transgénicos son peligrosos","Tras revisar casi 900 publicaciones, no se encontró más riesgo para la salud que en los cultivos convencionales.","Academias Nacionales de EE. UU., 2016","https://www.nationalacademies.org/news/2016/05/genetically-engineered-crops-experiences-and-prospects-new-report"),
  ("Lo sano es comer sin nada de sal","La OMS pide menos de 5 g de sal al día, no cero. La mayor parte de la sal que tomamos viene de los procesados, no del salero.","OMS (citada en Fayet-Moore et al., 2020)","https://mdpi.com/2304-8158/9/10/1490")]),
]

out = [css]
# cover
out.append(f'''<section class="page dark">
<div class="glow" style="width:150mm;height:150mm;right:-50mm;top:-40mm;background:radial-gradient(circle,#FFC23D55,#FFC23D00 70%)"></div>
<div class="glow" style="width:120mm;height:120mm;left:-50mm;bottom:-50mm;background:radial-gradient(circle,#E2483D44,#E2483D00 70%)"></div>
<div class="hdr"><span style="color:#F4EFE6;font-weight:700">Cuchara de Ciencia</span><span>{T}</span><span>Pág 01 / {N:02d}</span></div>
<div style="position:absolute;right:20mm;top:42mm;width:62mm;height:62mm;border-radius:50%;overflow:hidden;box-shadow:0 10mm 25mm rgba(0,0,0,.4)"><img src="{AV}" style="width:100%;height:100%"></div>
<div style="position:absolute;left:20mm;right:20mm;top:112mm">
<div class="label">Guía gratuita · Por Cuchara de Ciencia</div>
<h1>Los <em>30 mitos</em><br>de la comida,<br>desmontados</h1>
<p class="lead" style="margin-top:9mm;max-width:135mm"><b>Desayuno, proteína, café, sal rosa, detox…</b> Las 30 frases que más se repiten sobre comida, comparadas una a una con lo que dicen los estudios.</p>
<div class="author"><img src="{AV}"><div><div class="nm">Cuchara de Ciencia</div><div class="rl">@cucharadeciencia · Ciencia de la comida en 1 minuto</div></div></div>
</div>{ftr("Divulgación basada en estudios")}</section>''')
# intro
toc = "".join(f'<div><b>{i+1:02d}</b>{b[0]} · mitos {i*6+1}-{i*6+6}</div>' for i,b in enumerate(blocks))
out.append(f'''<section class="page dark">
<div class="glow" style="width:120mm;height:120mm;left:-50mm;bottom:-50mm;background:radial-gradient(circle,#FFC23D33,#FFC23D00 70%)"></div>
{hdr(2)}<div style="position:absolute;left:20mm;right:20mm;top:70mm">
<div class="bignum">30</div><div class="label">Cómo leer esta guía</div>
<h2 style="font-size:32pt;color:#fff">Cada mito, con su <em>estudio</em>.</h2>
<p class="lead" style="max-width:150mm">Para cada creencia te contamos qué dice la ciencia en dos líneas y de dónde sale: un ensayo, un metaanálisis o la postura de un organismo oficial (OMS, EFSA, AESAN).</p>
<p style="max-width:150mm">Cuando la evidencia tiene matices, lo decimos. Y esto es divulgación, no consejo médico: si tienes una enfermedad (renal, diabetes, celiaquía…), manda lo que te diga tu profesional sanitario.</p>
<div class="toc">{toc}<div><b>✓</b>Fuentes y enlaces · pág 08</div></div>
</div>{ftr("Introducción")}</section>''')
for i,(name,h2,lead,items) in enumerate(blocks):
    rows=""
    for j,(m,r,s,u) in enumerate(items):
        n=i*6+j+1
        src = f'<a href="{u}">{html.escape(s)}</a>' if u else html.escape(s)
        rows+=f'<div class="mrow"><div class="n">{n:02d}</div><div><div class="q">«{m}»</div><p>{r}</p><div class="s">Fuente · {src}</div></div></div>'
    out.append(f'''<section class="page">{hdr(i+3)}
<div class="label">{i+1:02d} · {name}</div><h2>{h2}</h2><p class="lead" style="font-size:11.5pt;margin-bottom:3mm">{lead}</p>
<div class="rows" style="margin-top:2mm">{rows}</div>{ftr(f"Bloque {i+1:02d}")}</section>''')
out.append(f'''<section class="page">{hdr(8)}
<div class="label">Antes de irte</div><h2>Lo que <em>no</em> lleva estudio único.</h2>
<p class="lead">Los mitos 4, 5, 6, 12, 17, 22, 23 y 24 se desmontan con nutrición básica (fisiología, composición de los alimentos o consenso clínico), no con un único ensayo. Los demás tienen su fuente enlazada en la propia fila: pulsa el nombre y vas al estudio.</p>
<div class="callout green"><b>Cómo detectar el próximo mito.</b> Desconfía cuando una frase promete mucho con un solo alimento, habla de «toxinas» sin decir cuáles, o se apoya en un estudio con ratones. Pregunta siempre: ¿en personas?, ¿cuántas?, ¿comparado con qué?</div>
<p style="font-size:9pt;margin-top:8mm">Divulgación basada en estudios y organismos oficiales, no consejo médico. Revisado en noviembre de 2026.</p>
<div class="cta"><img src="{AV}"><div><div class="t">Una cucharada de ciencia cada día.</div><div class="s">Mitos, cocina y supermercado, explicados con estudios en 1 minuto. Síguenos en Instagram: <b>@cucharadeciencia</b></div></div></div>
{ftr("Gracias por leer")}</section></body></html>''')
open('/home/claude/mitos/mitos.html','w',encoding='utf-8').write("\n".join(out))
