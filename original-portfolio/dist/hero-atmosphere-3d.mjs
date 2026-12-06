// Autoseph system map. Decorative canvas, with HTML controls as the source of truth.
import {
  AmbientLight, BoxGeometry, CircleGeometry, Color, DirectionalLight, EdgesGeometry,
  ExtrudeGeometry, Group, LineBasicMaterial, LineLoop, LineSegments, Mesh,
  MeshBasicMaterial, MeshStandardMaterial, OrthographicCamera, Path, PointLight,
  RingGeometry, Scene, Shape, SRGBColorSpace, Vector3, WebGLRenderer, BufferGeometry
} from './vendor/three/three.module.min.js';

const locate=(points,drawing)=>{
  for(const [index,[x,y]] of points.entries()) drawing[index?'lineTo':'moveTo']((x-20)*.092,(20-y)*.092);
  drawing.closePath();
  return drawing;
};
const outer=[[4,32],[18,6],[23,6],[36,32],[29,32],[26,26],[14,26],[11,32]];
const inner=[[17,20],[23,20],[20,13]];
const keys=['capture','followup','booking'];
const selectedColor=new Color('#ff826c');
const quietColor=new Color('#88354c');
const orbitPositions=[
  [-2.14,.69,.52],
  [1.87,1.03,-.58],
  [1.61,-1.30,.62]
];

export function mount(stage,art){
  if(!stage||stage.dataset.renderer)return;
  const canvas=stage.ownerDocument.createElement('canvas');
  const context=canvas.getContext('webgl2',{alpha:true,antialias:true,powerPreference:'low-power'});
  if(!context)return;
  const renderer=new WebGLRenderer({canvas,context,alpha:true,antialias:true});
  renderer.setClearColor(0x111014,0);
  renderer.outputColorSpace=SRGBColorSpace;
  const scene=new Scene();
  const camera=new OrthographicCamera(-3,3,2.08,-2.08,.1,40);
  camera.position.set(0,.15,8);
  camera.lookAt(0,0,0);
  scene.add(new AmbientLight(0xf6cade,1.75));
  const key=new DirectionalLight(0xffcfb9,2.5);key.position.set(-2,4,5);scene.add(key);
  const rim=new DirectionalLight(0xff304b,2.6);rim.position.set(3,-1,-2);scene.add(rim);
  const wash=new PointLight(0xff5f71,8,8);wash.position.set(-2,-2,2.8);scene.add(wash);

  const model=new Group(), circuit=new Group(), logo=new Group();
  scene.add(model);model.add(circuit,logo);
  const shape=locate(outer,new Shape());shape.holes.push(locate(inner,new Path()));
  const bevel={depth:.42,bevelEnabled:true,bevelThickness:.045,bevelSize:.044,bevelSegments:2,steps:1,curveSegments:2};
  const face=new MeshStandardMaterial({color:0x882138,roughness:.35,metalness:.28});
  const side=new MeshStandardMaterial({color:0x351421,roughness:.38,metalness:.35});
  const edgeMaterial=new LineBasicMaterial({color:0xffae9a,transparent:true,opacity:.61});
  const geometry=new ExtrudeGeometry(shape,bevel);
  const body=new Mesh(geometry,[face,side]);body.position.z=-.20;
  const edges=new LineSegments(new EdgesGeometry(geometry,31),edgeMaterial);body.add(edges);
  const underline=new Mesh(new BoxGeometry(1.10,.09,.28),[side,side,side,side,face,side]);
  underline.position.set(0,-1.35,.02);
  const accent=new LineSegments(new EdgesGeometry(underline.geometry),edgeMaterial);underline.add(accent);
  logo.add(body,underline);

  function wire(radiusX,radiusY,tilt,offset,opacity){
    const points=[];
    for(let n=0;n<96;n++){
      const a=n/96*Math.PI*2;
      const x=Math.cos(a)*radiusX,y=Math.sin(a)*radiusY;
      points.push(new Vector3(x*Math.cos(tilt)-y*Math.sin(tilt),x*Math.sin(tilt)+y*Math.cos(tilt),
        offset+Math.sin(a)*.64));
    }
    const r=new LineLoop(new BufferGeometry().setFromPoints(points),new LineBasicMaterial({
      color:0xe57584,transparent:true,opacity
    }));
    circuit.add(r);
  }
  wire(2.56,1.02,-.35,-.10,.67);
  wire(2.73,1.14,-.35,-.15,.28);
  wire(2.44,1.48,.38,-.57,.35);
  wire(2.61,1.63,.38,-.61,.20);
  wire(2.27,1.82,.21,-.78,.18);

  const dotGeo=new CircleGeometry(.081,20);
  const haloGeo=new RingGeometry(.13,.148,30);
  const nodeGeo=new RingGeometry(.195,.206,4);
  const nodes=orbitPositions.map((position,i)=>{
    const node=new Group(), disc=new Mesh(dotGeo,new MeshBasicMaterial({color:quietColor}));
    const halo=new Mesh(haloGeo,new MeshBasicMaterial({color:quietColor,transparent:true,opacity:.6}));
    const diamond=new Mesh(nodeGeo,new MeshBasicMaterial({color:0xeca0a2,transparent:true,opacity:.42}));
    diamond.rotation.z=Math.PI/4;
    node.add(disc,halo,diamond);node.position.set(...position);circuit.add(node);
    const route=[new Vector3(...position),new Vector3(position[0]*.71,position[1]*1.22,position[2]-.18),
      new Vector3(position[0]*.43,position[1]*.63,-.20)];
    const tracer=new LineSegments(new BufferGeometry().setFromPoints([route[0],route[1],route[1],route[2]]),
      new LineBasicMaterial({color:0xf58a91,transparent:true,opacity:.30}));
    circuit.add(tracer);
    return {node,disc,halo,diamond,tracer,i};
  });
  const footerHatch=[];
  for(let i=-17;i<=17;i++){
    const x=i*.105, y=-1.70;
    footerHatch.push(new Vector3(x,y,-.65),new Vector3(x,y+(i%4===0?.105:.055),-.65));
  }
  const guide=new LineSegments(new BufferGeometry().setFromPoints(footerHatch),
    new LineBasicMaterial({color:0x994154,transparent:true,opacity:.55}));
  model.add(guide);
  const reduce=matchMedia('(prefers-reduced-motion: reduce)'),
    compact=matchMedia('(max-width: 725px)'),
    fine=matchMedia('(hover:hover) and (pointer:fine)');
  let hoverX=0,hoverY=0,raf=0,visible=false,dead=false,last=0;
  let active=Math.max(0,keys.indexOf(art.dataset.scene));

  const effectsOff=()=>reduce.matches||document.documentElement.dataset.visualMotion==='off';
  function draw(now){
    const t=now/1000;
    wash.position.set(Math.sin(t*.74)*2.9,Math.cos(t*.48)*1.65,2.65);
    wash.intensity=7+3.5*(.5+.5*Math.sin(t*.74));
    const angle=[-.36,.19,.36][active]+hoverX*.32+Math.sin(t*.85)*.085;
    logo.rotation.x+=( -.08+hoverY*.14-logo.rotation.x)*.10;
    logo.rotation.y+=(angle-logo.rotation.y)*.09;
    logo.rotation.z+=(.08-hoverX*.12-logo.rotation.z)*.10;
    logo.position.y=.10+Math.sin(t*1.15)*.054;
    circuit.rotation.z=-.10+Math.sin(t*.62)*.037;
    circuit.rotation.y=-.10+hoverX*.11;
    for(const {node,disc,halo,diamond,tracer,i} of nodes){
      const selected=i===active;
      const goal=selected?1.18+Math.sin(t*4.6)*.075:.89;
      node.scale.setScalar(node.scale.x+(goal-node.scale.x)*.15);
      disc.material.color.lerp(selected?selectedColor:quietColor,.16);
      halo.material.color.copy(disc.material.color);
      halo.material.opacity=selected?.86:.42;
      diamond.material.opacity=selected?.75:.29;
      tracer.material.opacity=selected?.67:.25;
    }
    renderer.render(scene,camera);
  }
  function update(time){
    raf=0;
    if(!visible||dead||document.hidden||effectsOff())return;
    const t=Math.min((time-last)/16.7,3);last=time;
    if(canvas.width&&canvas.height){
      const f=1-Math.pow(.84,t);
      model.rotation.x+=(hoverY*.13-model.rotation.x)*f;
      model.rotation.y+=(hoverX*.13-model.rotation.y)*f;
      draw(time);
    }
    raf=requestAnimationFrame(update);
  }
  function start(){if(!raf&&visible&&!dead&&!document.hidden&&!effectsOff()){last=performance.now();raf=requestAnimationFrame(update);}}
  function stop(){if(raf){cancelAnimationFrame(raf);raf=0;}}
  function resize(){
    if(dead)return;
    const {width,height}=stage.getBoundingClientRect();
    if(width<1||height<1)return;
    const ratio=width/height;
    camera.left=-2.08*ratio;camera.right=2.08*ratio;
    camera.updateProjectionMatrix();
    renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,compact.matches?1.2:1.55));
    renderer.setSize(width,height,false);
    draw(performance.now());
  }
  art.addEventListener('systemchange',()=>{
    active=Math.max(0,keys.indexOf(art.dataset.scene));
    if(!raf&&!dead&&!reduce.matches)draw(performance.now());
  });
  stage.addEventListener('pointermove',ev=>{
    if(!fine.matches||ev.pointerType!=='mouse')return;
    const b=stage.getBoundingClientRect();
    hoverX=(ev.clientX-b.left)/b.width-.5;hoverY=(ev.clientY-b.top)/b.height-.5;
  },{passive:true});
  stage.addEventListener('pointerleave',()=>{hoverX=hoverY=0;});
  canvas.addEventListener('webglcontextlost',()=>{
    dead=true;stop();delete stage.dataset.renderer;
  });
  reduce.addEventListener?.('change',()=>{if(reduce.matches)stop();else{resize();start();}});
  document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
  document.addEventListener('autosephmotionchange',()=>effectsOff()?stop():start());
  resize();
  stage.querySelector('.hero-canvas').append(canvas);
  stage.dataset.renderer='webgl';
  if('ResizeObserver' in window)new ResizeObserver(resize).observe(stage);
  else window.addEventListener('resize',resize,{passive:true});
  if('IntersectionObserver' in window){
    new IntersectionObserver(entries=>{
      visible=entries.some(e=>e.isIntersecting);
      if(visible)start();else stop();
    }).observe(stage);
  }else{visible=true;start();}
}
