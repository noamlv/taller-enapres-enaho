"""Análisis de referencia para las dos sesiones. Ejecutar desde Laboratorio."""
from pathlib import Path
import json
import unicodedata
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.collections import PatchCollection
from scipy import stats
import statsmodels.formula.api as smf
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan, linear_reset
from statsmodels.stats.outliers_influence import variance_inflation_factor
from great_tables import GT

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'resultados'
OUT.mkdir(exist_ok=True)
BLUE, TEAL, GOLD = '#12345a', '#187f83', '#d69a35'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
 'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':BLUE,
 'text.color':BLUE,'axes.titleweight':'bold','figure.facecolor':'white',
 'savefig.facecolor':'white','axes.titlesize':15})

def save(fig, name, note):
    fig.text(.02,.015,note,fontsize=9,color='#505b66',ha='left')
    fig.tight_layout(rect=(0,.07,1,1))
    fig.savefig(OUT/f'{name}.png',dpi=180)
    plt.close(fig)

def table(df, name, title, note, decimals=2):
    df.to_csv(OUT/f'{name}.csv',index=False,encoding='utf-8-sig')
    gt=GT(df).tab_header(title=title).tab_source_note(source_note=note)
    numeric=df.select_dtypes(include='number').columns.tolist()
    if numeric: gt=gt.fmt_number(columns=numeric,decimals=decimals,locale='es')
    gt=gt.opt_row_striping().tab_options(table_font_names=['Georgia','serif'],table_width='100%')
    (OUT/f'{name}.html').write_text(gt.as_raw_html(),encoding='utf-8')

def wmean(data, var):
    sub=data.loc[data[var].notna() & data.peso_hogar.gt(0)]
    return np.average(sub[var],weights=sub.peso_hogar)

def normalize(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha())

def sesion1():
    d=pd.read_csv(ROOT/'datos/enapres_servicios_2025.csv',dtype={'departamento_codigo':str})
    assert d.id_hogar.is_unique and len(d)==40810
    labels={'electricidad':'Electricidad de red','desague_red':'Desagüe de red','internet':'Internet en el hogar'}
    rows=[{'Servicio':lab,'Hogares observados':int(d[v].notna().sum()),
           'Porcentaje ponderado':100*wmean(d,v)} for v,lab in labels.items()]
    tab=pd.DataFrame(rows)
    note='ENAPRES 2025, capítulo 100E. Porcentajes ponderados con el factor de hogares. Elaboración docente.'
    table(tab,'s1_servicios','Servicios y conectividad de los hogares',note,1)
    resumen=d.habitaciones.describe(percentiles=[.25,.5,.75]).rename(index={
        'count':'Casos','mean':'Media','std':'Desviación estándar','min':'Mínimo',
        '25%':'Primer cuartil','50%':'Mediana','75%':'Tercer cuartil','max':'Máximo'}).rename_axis('Estadístico').reset_index(name='Habitaciones')
    table(resumen,'s1_resumen','Distribución de habitaciones', 'Resumen de registros sin ponderar. Excluye baño, cocina, pasadizos y garaje.')
    fig,ax=plt.subplots(figsize=(9.5,5))
    bars=ax.barh(tab.Servicio[::-1],tab['Porcentaje ponderado'][::-1],color=[TEAL,BLUE,GOLD])
    ax.bar_label(bars,fmt='%.1f %%',padding=5)
    ax.set(xlim=(0,105),xlabel='Hogares (%)',title='Acceso a servicios y conectividad')
    save(fig,'s1_barras',note)

    areas=['Urbano','Rural']
    internet=[100*wmean(d[d.area.eq(a)],'internet') for a in areas]
    fig,ax=plt.subplots(figsize=(9.5,4.8))
    ax.barh(areas,internet,color=TEAL,label='Con internet')
    ax.barh(areas,100-np.array(internet),left=internet,color='#dbe4ec',label='Sin internet')
    for y,p in enumerate(internet):
        if p >= 10:
            ax.text(p/2,y,f'{p:.1f} %',ha='center',va='center',color='white',weight='bold')
        else:
            ax.annotate(f'{p:.1f} %',(p/2,y),xytext=(18,18),textcoords='offset points',weight='bold',color=BLUE)
        ax.text(p+(100-p)/2,y,f'{100-p:.1f} %',ha='center',va='center')
    ax.set(xlim=(0,100),xlabel='Hogares (%)',title='Conectividad por área de residencia')
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.14),ncol=2,frameon=False)
    save(fig,'s1_apiladas',note)

    fig,ax=plt.subplots(figsize=(9.5,5))
    bins=np.arange(.5,19.5,1)
    ax.hist(d.habitaciones,bins=bins,weights=100*d.peso_hogar/d.peso_hogar.sum(),color=BLUE,edgecolor='white')
    ax.set(xlabel='Habitaciones',ylabel='Hogares (%)',title='Distribución del espacio de la vivienda',xticks=range(1,19,2))
    save(fig,'s1_histograma',note)
    fig,ax=plt.subplots(figsize=(9.5,5))
    ax.boxplot([d.loc[d.area.eq(a),'habitaciones'].dropna() for a in areas],tick_labels=areas,
      patch_artist=True,boxprops={'facecolor':'#cce4e4'},medianprops={'color':BLUE},
      flierprops={'marker':'.','markersize':3,'alpha':.25})
    ax.set(ylabel='Habitaciones',title='Mediana y dispersión por área')
    save(fig,'s1_cajas','ENAPRES 2025. Cajas sin ponderar. Se muestran los valores extremos, sin excluirlos del análisis.')

    dept=pd.DataFrame([{'Departamento':name,**{lab:100*wmean(g,v) for v,lab in labels.items()},
            'Hogares observados':len(g)} for name,g in d.groupby('departamento')])
    table(dept,'s1_departamentos','Servicios por departamento',note,1)
    ranked=dept.sort_values('Internet en el hogar')
    fig,ax=plt.subplots(figsize=(9,9))
    ax.hlines(ranked.Departamento,0,ranked['Internet en el hogar'],color='#c6d7e5',lw=2)
    ax.scatter(ranked['Internet en el hogar'],ranked.Departamento,s=35,color=TEAL)
    for _,r in ranked.iterrows(): ax.annotate(f'{r["Internet en el hogar"]:.1f}',(r['Internet en el hogar'],r.Departamento),xytext=(6,0),textcoords='offset points',va='center',fontsize=9)
    ax.set(xlim=(0,100),xlabel='Hogares con internet (%)',title='Conectividad por departamento')
    save(fig,'s1_ranking',note)
    fig,ax=plt.subplots(figsize=(8.5,9))
    vals=ranked[list(labels.values())].to_numpy()
    im=ax.imshow(vals,aspect='auto',vmin=0,vmax=100,cmap='YlGnBu')
    ax.set(yticks=range(len(ranked)),yticklabels=ranked.Departamento,
      xticks=range(3),xticklabels=['Electricidad','Desagüe','Internet'],title='Perfiles territoriales de servicios')
    for i in range(vals.shape[0]):
        for j in range(3): ax.text(j,i,f'{vals[i,j]:.0f}',ha='center',va='center',fontsize=9,color='white' if vals[i,j]>60 else BLUE)
    fig.colorbar(im,ax=ax,label='Hogares (%)',shrink=.7)
    save(fig,'s1_calor',note)

    geo=json.loads((ROOT/'datos/peru_departamentos.geojson').read_text())
    values={normalize(r.Departamento):r['Internet en el hogar'] for _,r in dept.iterrows()}
    assert set(values)=={normalize(f['properties']['nom']) for f in geo['features']}
    patches,colors=[],[]
    for f in geo['features']:
        geom=f['geometry']; polys=[geom['coordinates']] if geom['type']=='Polygon' else geom['coordinates']
        for poly in polys:
            patches.append(Polygon(poly[0],closed=True)); colors.append(values[normalize(f['properties']['nom'])])
    fig,ax=plt.subplots(figsize=(8,8.7))
    pc=PatchCollection(patches,cmap='YlGnBu',edgecolor='white',linewidth=.7)
    pc.set_array(np.array(colors)); pc.set_clim(0,100); ax.add_collection(pc)
    ax.autoscale_view();ax.set_aspect(1/np.cos(np.deg2rad(-9)));ax.axis('off')
    ax.set_title('Hogares con conexión a internet\nENAPRES 2025',loc='left')
    fig.colorbar(pc,ax=ax,fraction=.035,pad=.02,label='Hogares (%)',shrink=.65)
    save(fig,'s1_mapa','Porcentajes ponderados. 25 ámbitos enlazados, incluido Callao.\nGeometría del proyecto docente. Mapa ilustrativo, sin intervalos de precisión.')
    result={'n':len(d),'internet_urbano':internet[0],'internet_rural':internet[1], 'servicios':rows,'mapa_uniones':len(values)}
    (OUT/'s1_resultados.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    return result

def sesion2():
    d=pd.read_csv(ROOT/'datos/enaho_economia_2026.csv',dtype={'conglomerado':str})
    assert d.id_hogar.is_unique and set(d.mes)=={4,5,6}
    d['minimo_miles']=d.minimo_mensual/1000
    d['urbano']=d.area.eq('Urbano').astype(int)
    x=d.dropna(subset=['compras_alimentos_15d','minimo_mensual','area','mes']).copy()
    assert (x[['compras_alimentos_15d','minimo_mensual']]>=0).all().all()
    # Classical tests are teaching examples, without survey-design adjustment.
    pear=stats.pearsonr(x.minimo_mensual,x.compras_alimentos_15d)
    spear=stats.spearmanr(x.minimo_mensual,x.compras_alimentos_15d)
    corr=pd.DataFrame({'Método':['Pearson','Spearman'],'Coeficiente':[pear.statistic,spear.statistic],
                       'p clásico':[f'{pear.pvalue:.3g}',f'{spear.pvalue:.3g}'],'Casos':[len(x)]*2})
    table(corr,'s2_correlacion','Necesidad económica declarada y compras alimentarias',
          'ENAHO, abril–junio de 2026. Pruebas clásicas sin ajuste del diseño muestral. Ejercicio metodológico.',4)
    fig,ax=plt.subplots(figsize=(9.5,5.8))
    for area,c in [('Rural',GOLD),('Urbano',TEAL)]:
        g=x[x.area.eq(area)]
        ax.scatter(g.minimo_mensual,g.compras_alimentos_15d,s=9,alpha=.25,color=c,label=area,rasterized=True)
    ax.set(xlabel='Monto mínimo mensual declarado (S/)',ylabel='Compras alimentarias en 15 días (S/)',title='Dos dimensiones de la economía del hogar')
    ax.legend(frameon=False)
    save(fig,'s2_dispersion','ENAHO abril–junio 2026. Casos completos, sin ponderar. Se conservan los valores extremos.')
    cols=['compras_alimentos_15d','minimo_mensual','productos_alimentos']
    cm=x[cols].corr()
    fig,ax=plt.subplots(figsize=(7.8,5.8))
    im=ax.imshow(cm,vmin=-1,vmax=1,cmap='BrBG')
    names=['Compras\n15 días','Mínimo\nmensual','Productos\nconsumidos']
    ax.set(xticks=range(3),yticks=range(3),xticklabels=names,yticklabels=names,title='Matriz de correlaciones de Pearson')
    for i in range(3):
        for j in range(3):ax.text(j,i,f'{cm.iloc[i,j]:.2f}',ha='center',va='center',color='white' if abs(cm.iloc[i,j])>.6 else BLUE)
    fig.colorbar(im,ax=ax,shrink=.7)
    save(fig,'s2_correlaciones','ENAHO abril–junio 2026. Asociaciones descriptivas de casos completos, sin ponderar.')

    comp=d.dropna(subset=['compras_alimentos_15d','area'])
    u=comp.loc[comp.area.eq('Urbano'),'compras_alimentos_15d']
    r=comp.loc[comp.area.eq('Rural'),'compras_alimentos_15d']
    welch=stats.ttest_ind(u,r,equal_var=False)
    ci=welch.confidence_interval()
    means=[]
    for name,g in [('Urbano',u),('Rural',r)]:
        se=g.std(ddof=1)/np.sqrt(len(g)); margin=stats.t.ppf(.975,len(g)-1)*se
        means.append({'Área':name,'Casos':len(g),'Media (S/)':g.mean(),'Mediana (S/)':g.median(),
                      'IC inferior':g.mean()-margin,'IC superior':g.mean()+margin})
    mt=pd.DataFrame(means)
    table(mt,'s2_medias','Compras alimentarias por área', 'Medias e IC clásicos del 95 %, sin ponderar. No incorporan conglomeración.')
    wt=pd.DataFrame({'Contraste':['Urbano menos rural'],'Diferencia (S/)':[u.mean()-r.mean()],
       'IC inferior':[ci.low],'IC superior':[ci.high],'t Welch':[welch.statistic],'gl':[welch.df],'p clásico':[f'{welch.pvalue:.3g}']})
    table(wt,'s2_welch','Diferencia de medias con Welch','Prueba bilateral. No requiere igualdad de varianzas. Ejemplo sin ajuste por encuesta.',4)
    fig,ax=plt.subplots(figsize=(9,5.7))
    violin=ax.violinplot([u,r],showmedians=True,showextrema=False)
    for b,c in zip(violin['bodies'],[TEAL,GOLD]):b.set_facecolor(c);b.set_alpha(.7)
    ax.boxplot([u,r],widths=.13,showfliers=False,medianprops={'color':BLUE})
    ax.set(xticks=[1,2],xticklabels=['Urbano','Rural'],ylabel='Compras en 15 días (S/)',title='Distribución de las compras alimentarias')
    save(fig,'s2_violin','ENAHO abril–junio 2026. Distribuciones sin ponderar. Caja con mediana y rango intercuartílico.')
    fig,ax=plt.subplots(figsize=(8.7,4.7))
    for i,row in mt.iterrows():
        ax.errorbar(row['Media (S/)'],i,xerr=[[row['Media (S/)']-row['IC inferior']],[row['IC superior']-row['Media (S/)']]],fmt='o',color=[TEAL,GOLD][i],capsize=5,markersize=8)
        ax.annotate(f"S/ {row['Media (S/)']:.1f}",(row['Media (S/)'],i),xytext=(0,14),textcoords='offset points',ha='center')
    ax.set(yticks=[0,1],yticklabels=mt['Área'],ylim=(-.6,1.6),xlabel='Media e IC clásico del 95 % (S/)',title='Comparación de medias')
    save(fig,'s2_intervalos','ENAHO abril–junio 2026. IC ilustrativos que no incorporan diseño muestral.')

    formula='compras_alimentos_15d ~ minimo_miles + urbano + C(mes)'
    model=smf.ols(formula,data=x,missing='raise').fit(cov_type='HC3')
    names={'Intercept':'Constante (rural, abril)','minimo_miles':'S/ 1 000 más de mínimo mensual',
           'urbano':'Urbano frente a rural','C(mes)[T.5]':'Mayo frente a abril','C(mes)[T.6]':'Junio frente a abril'}
    interval=model.conf_int()
    coefs=pd.DataFrame([{'Término':names[param],'Coeficiente (S/)':model.params[param],
      'IC inferior':interval.loc[param,0],'IC superior':interval.loc[param,1],
      'p':f'{model.pvalues[param]:.3g}'} for param in model.params.index])
    table(coefs,'s2_regresion','Regresión lineal de las compras alimentarias',
      f'{len(x)} casos completos. OLS con errores estándar HC3. Intervalos didácticos sin ajuste por el diseño de encuesta.')
    fig,ax=plt.subplots(figsize=(10,5))
    focus=coefs[coefs['Término'].isin([names['minimo_miles'],names['urbano']])]
    ax.errorbar(focus['Coeficiente (S/)'],np.arange(len(focus)),
      xerr=[focus['Coeficiente (S/)']-focus['IC inferior'],focus['IC superior']-focus['Coeficiente (S/)']],
      fmt='o',capsize=4,color=TEAL)
    ax.axvline(0,color='#677483',lw=1)
    ax.set(yticks=[0,1],yticklabels=[names['minimo_miles'],names['urbano']],xlabel='Cambio asociado en compras de 15 días (S/), IC 95 %',title='Asociaciones ajustadas')
    ax.set_ylim(-.4,1.4)
    save(fig,'s2_coeficientes','ENAHO abril–junio 2026. OLS con HC3, sin ajuste por diseño muestral.')
    fig,axes=plt.subplots(1,2,figsize=(11,5))
    axes[0].hexbin(model.fittedvalues,model.resid,gridsize=35,mincnt=1,cmap='Blues')
    axes[0].axhline(0,color=GOLD,lw=1.5)
    axes[0].set(xlabel='Valores ajustados (S/)',ylabel='Residuos (S/)',title='Residuos frente a ajuste')
    sm.qqplot(model.resid,line='s',ax=axes[1],markerfacecolor=TEAL,markeredgecolor=TEAL,alpha=.25,markersize=3)
    axes[1].set(title='Gráfico Q–Q de residuos',xlabel='Cuantiles teóricos',ylabel='Cuantiles observados')
    save(fig,'s2_diagnosticos','Diagnóstico del modelo OLS. Curvatura, dispersión desigual y colas requieren revisión del modelo.')
    design=model.model.exog
    vif=pd.DataFrame([{'Término':names[param],'VIF':variance_inflation_factor(design,j)}
      for j,param in enumerate(model.model.exog_names) if param!='Intercept'])
    table(vif,'s2_vif','Colinealidad entre columnas del modelo',
      'VIF por término, sin constante. Mayo y junio son indicadores con abril como referencia.')
    reset=linear_reset(model,power=2,use_f=True,cov_type='HC3')
    _,bp_p,bp_f,_=het_breuschpagan(model.resid,design)
    cook=model.get_influence().cooks_distance[0]
    max_i=int(np.argmax(cook))
    reduced=smf.ols(formula,data=x.drop(index=x.index[max_i]),missing='raise').fit()
    diagnostic=pd.DataFrame([
      {'Revisión':'Forma funcional (RESET, término cuadrático)','Resultado':f'F = {float(reset.fvalue):.2f}; p = {float(reset.pvalue):.3g}'},
      {'Revisión':'Varianza no constante (Koenker–Breusch–Pagan)','Resultado':f'p LM = {bp_p:.3g}'},
      {'Revisión':'Mayor distancia de Cook','Resultado':f'{cook[max_i]:.3f}'},
      {'Revisión':'Coeficiente del mínimo mensual sin el caso más influyente','Resultado':f'S/ {reduced.params["minimo_miles"]:.2f} (comparación, no exclusión)'},
      {'Revisión':'Autocorrelación temporal','Resultado':'No evaluable con el orden de las filas; datos de corte transversal'},
    ])
    table(diagnostic,'s2_revision','Revisión del modelo de compras alimentarias',
      'Pruebas y medidas exploratorias, sin ajuste por diseño. El modelo principal conserva todos sus casos completos.')
    result={'n_original':len(d),'n_modelo':len(x),'excluidos_modelo':len(d)-len(x),
      'pearson':float(pear.statistic),'spearman':float(spear.statistic),'media_urbana':u.mean(),'media_rural':r.mean(),
      'diferencia':u.mean()-r.mean(),'welch_p':float(welch.pvalue),'r2':model.rsquared,
      'beta_minimo':model.params['minimo_miles'],'beta_urbano':model.params['urbano'],
      'vif_max':float(vif.VIF.max()),'reset_p':float(reset.pvalue),'bp_p':float(bp_p),
      'cook_max':float(cook[max_i]),'beta_minimo_sin_caso':float(reduced.params['minimo_miles'])}
    (OUT/'s2_resultados.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    return result

if __name__=='__main__':
    print(json.dumps({'sesion1':sesion1(),'sesion2':sesion2()},ensure_ascii=False,indent=2))
