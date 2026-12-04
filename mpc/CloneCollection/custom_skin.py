# Re-layout SDK skin without losing the duplicate version keys in overlays.
import sys,json,copy
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'tools'))
import gen_ui as g
out=root/'build'/'Jerzy Audio - VST - Jerzy Clone Collection'/'Plugin Skins'
def get(o,k): return next(v for a,v in o if a==k)
def put(o,k,v):
 for i,(a,b) in enumerate(o):
  if a==k: o[i]=(a,v);return
 o.append((k,v))
def load(p): return json.loads(p.read_text(),object_pairs_hook=g.Obj)
t=load(out/'TUI.json')
pd=get(t,'pageData')
tab=get(pd,'tabs')[0]
definition=get(tab,'componentDefinition')
old=get(definition,'componentsData')
by={get(get(e,'componentData'),'name'):e for e in old}
defs=get(get(pd,'componentDefinitions'),'localComponentDefinitions')
def add(name,comp): defs.append(g.obj(('key',name),('value',comp)))
style={'accent':'ffac72e8','muted':'fff3f0e5','text':'ffac72e8'}
def label(name,kind,bounds,colour='fff3f0e5',height=19,text=None):
 return g.entry(name,'Label',g.label_data(kind,colour,height,'horizontallyCentred verticallyCentred',text),bounds,'No','Show','Always',remap=[('Data','Parameter 0')] if kind=='Text' else [])
def image(name,path,bounds,condition=None):
 return g.entry(name,'Image',g.obj(('version',2),('imageType','Regular'),('colour','0'),('image',path)),bounds,'No','Hide' if condition else 'Show','Always',remap=[('Data','Parameter 0')],invalidating=[condition] if condition else None)
def control(name,kind,bounds,param,condition=None):
 return g.entry(name,kind,g.obj(('version',1),('handleName','Data')),bounds,'Yes','Hide','Always',remap=[('Data','Parameter '+str(param))],invalidating=[condition] if condition else None)
def knob(name,caption,accent,menu=False):
 children=[g.entry('knob','Knob',g.knob_filmstrip_data('clone-knob.png',101),'56 0 124 124','No','Show','Always'),label('name','Text','0 123 236 23',height=18,text=caption),label('value','Value','0 146 236 22',accent,16)]
 add(name,g.component_definition(g.control_actions('menu overlay' if menu else 'knob overlay'),children,'00000000'))
def button(name,on,off,w,h):
 add(name,g.component_definition(g.control_actions('menu overlay',False),[g.entry('switch','Button',g.button_data(on,off,1,1),f'0 0 {w} {h}','No','Show','Always')],'00000000'))
def model_menu():
 add('modelMenu',g.component_definition([g.action('Mouse Down','Q-Link','Data',''),g.action('Double Click','Show Overlay','Data','menu overlay'),g.action('Enter Pressed','Show Overlay','Data','menu overlay')],[label('value','Value','0 0 640 42',height=26)],'00000000'))
model_menu()
# Draw panel as a uniformly scaled 760x620 design, centered on the MPC tab.
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(d,xy,s,size,colour): d.text(xy,s,font=ImageFont.truetype(font,size),fill=colour,anchor='mm')
for family,accent in [('clone',(172,114,232)),('mistress',(238,99,156))]:
 im=Image.new('RGB',(760,620),(19,21,23));d=ImageDraw.Draw(im)
 d.rounded_rectangle((12,10,748,610),30,fill=(106,108,108))
 d.rounded_rectangle((16,12,744,604),28,fill=(187,188,181))
 random=42
 for i in range(12000):
  random=(1664525*random+1013904223)&0xffffffff;x=20+random%720
  random=(1664525*random+1013904223)&0xffffffff;y=16+random%580;c=145+(random&63);d.point((x,y),fill=(c,c,c-4))
 d.rounded_rectangle((32,28,728,588),22,fill=accent)
 d.rounded_rectangle((36,32,724,584),18,fill=(18,20,23))
 for x in (50,710):
  for y in (46,570):
   d.ellipse((x-6,y-6,x+6,y+6),fill=(103,107,108));d.line((x-3,y+2,x+3,y-2),fill=(26,28,29),width=2)
 txt(d,(160,52),'J E R Z Y   A U D I O',12,(193,194,185))
 txt(d,(585,52),'BBD MODULATION / 01',11,(154,156,151))
 d.rounded_rectangle((100,76,660,118),8,fill=(38,39,43))
 txt(d,(635,97),'v',17,accent)
 txt(d,(582,496),'CLONE COLLECTION',17,accent)
 txt(d,(582,520),'CHORUS / VIBRATO / FLANGER',9,(197,198,188))
 txt(d,(175,573),'TOUCH / Q-LINK',10,(142,146,144))
 txt(d,(580,573),'DOUBLE TAP: EDIT',10,(142,146,144))
 im.save(out/(family+'-panel.png'))
def switch_asset(name,labeltext,active,accent=(172,114,232),size=(185,42)):
 im=Image.new('RGBA',size);d=ImageDraw.Draw(im)
 d.rounded_rectangle((0,0,size[0]-1,size[1]-1),7,fill=accent if active else (41,43,46))
 txt(d,(size[0]//2,size[1]//2),labeltext,12,(18,20,23) if active else (216,215,204))
 im.save(out/name)
for name,a,b,size in [('filter','FILTER MATRIX: ON','FILTER MATRIX: OFF',(185,42)),('sync','BPM SYNC','FREE',(90,25))]:
 switch_asset(name+'_on.png',a,True,size=size);switch_asset(name+'_off.png',b,False,size=size)
im=Image.new('RGBA',(64,64));d=ImageDraw.Draw(im)
for x,y,r,c in [(32,34,28,(9,10,11)),(32,32,26,(173,174,168)),(32,31,21,(82,87,89)),(32,29,17,(220,220,209)),(30,26,12,(162,166,161))]:
 d.ellipse((x-r,y-r,x+r,y+r),fill=c)
im.save(out/'foot.png')
for fam,col in [('clone',(172,114,232)),('mistress',(238,99,156))]:
 im=Image.new('RGBA',(22,44));d=ImageDraw.Draw(im)
 for y,c in [(11,col),(33,(61,38,40))]:
  d.ellipse((1,y-10,21,y+10),fill=(6,6,7));d.ellipse((5,y-6,17,y+6),fill=c)
 im.save(out/(fam+'-led.png'))
# Fit the original 760:620 panel in the 1280:628 tab, with no aspect distortion.
# Keep the visual layout and use a separate Q-Link mapping for all parameters.
X=260
def rect(x,y,w,h): return f'{X+x} {y} {w} {h}'
children=[image('default panel','clone-panel.png',rect(0,0,760,620))]
for i in range(3,14): children.append(image('mistress panel '+str(i),'mistress-panel.png',rect(0,0,760,620),f'IndexedEnabling/{i}/14/Parameter 5'))
children.append(control('Circuit','modelMenu',rect(60,76,640,42),5))
# Native control components use a 236x168 local canvas; scaled to original geometry.
for name,cap in [('rate','RATE'),('division','RATE'),('depth','DEPTH'),('range','RANGE'),('color','COLOR / FEEDBACK'),('mix','CHORUS / VIBRATO'),('level','OUTPUT'),('stereo','STEREO WIDTH')]:
 knob(name,cap,'ffac72e8',name=='division')
def dial(name,kind,x,y,p,cond=None): children.append(control(name,kind,rect(x-118,y-62,236,168),p,cond))
dial('Rate','rate',160,191,0,'IndexedEnabling/0/2/Parameter 9')
dial('Synced Rate','division',160,191,10,'IndexedEnabling/1/2/Parameter 9')
for i in range(14):
 cond=f'IndexedEnabling/{i}/14/Parameter 5'
 dial('Depth '+str(i),'depth' if i<3 else 'range',380,191,1,cond)
 if i>=3: dial('Color '+str(i),'color',600,191,3,cond)
 else:
  children.append(image('Inactive Color '+str(i),'inactive-color.png',rect(538,129,124,124),cond))
  e=label('Inactive label '+str(i),'Text',rect(482,252,236,23),'ff646769',18,'COLOR (NOT USED)')
  # label is static, so explicitly hide it when the model condition is invalid
  b=get(e,'bounds');put(b,'version',2);put(b,'showWhenDataModelInvalid','Hide');put(b,'additionalInvalidatingHandles',[cond]);children.append(e)
for name,x,p in [('mix',160,2),('level',380,4),('stereo',600,6)]: dial(name,name,x,363,p)
button('filterSwitch','filter_on.png','filter_off.png',185,42)
button('syncSwitch','sync_on.png','sync_off.png',90,25)
button('footSwitch','foot.png','foot.png',64,64)
children.extend([control('Filter Matrix','filterSwitch',rect(86,485,185,42),7),control('Tempo Sync','syncSwitch',rect(86,535,90,25),9),control('Bypass','footSwitch',rect(348,504,64,64),8)])
add('divisionMenu',g.component_definition(g.control_actions('menu overlay'),[label('value','Value','0 0 90 25',height=14)],'ff292b2e'))
children.append(control('Beat Division','divisionMenu',rect(181,535,90,25),10))
for i in range(14):
 children.append(g.entry('Active LED '+str(i),'Image',g.obj(('version',2),('imageType','FilmStrip'),('colour','0'),('image',('clone' if i<3 else 'mistress')+'-led.png'),('numFrames',2),('handleName','Parameter 8')),rect(369,471,22,22),'No','Hide','Always',invalidating=[f'IndexedEnabling/{i}/14/Parameter 5']))
strip=Image.open(out/'clone-knob.png');strip.crop((0,0,124,124)).save(out/'inactive-color.png')
put(definition,'componentsData',children)
canvas=Image.new('RGB',(1280,628),(19,21,23))
canvas.paste(Image.open(out/'clone-panel.png'),(X,0))
canvas.save(out/'full-panel.png')
children.pop(0) # default panel is baked into the exact-sized tab background
put(definition,'backgroundData',g.background_data('ff131517','full-panel.png'))
# Keep the original panel uncluttered; group mapping is fixed, not conditional.
put(tab,'qlinkBoundsData',[rect(60,75,640,44),rect(35,128,686,170),rect(35,300,686,170),rect(80,470,340,104)])
(out/'TUI.json').write_text(g.dump_json(t)+'\n')
# Original SDK mapping remains valid for all eleven controls.
for name in g.referenced_images(t,set()):
 assert (out/name).is_file(),name
print('Custom pedal layout generated; all referenced images exist.')
# Preserve repeated version keys and confirm the exact-size background and strip.
assert Image.open(out/'full-panel.png').size==(1280,628)
assert Image.open(out/'clone-knob.png').size==(124,124*101)
assert g.dump_json(load(out/'TUI.json'))==g.dump_json(t)
print('Skin dimensions and ordered JSON round trip PASS.')
