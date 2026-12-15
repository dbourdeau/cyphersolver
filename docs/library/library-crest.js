import * as THREE from 'three';

// The broad end in Weber 635 shows two tall pierced sprays, a low pointed
// centre and small scrolls at the ends. Figure 5 resolves the rolled leaves.
// The obscured faces continue the same joinery.
export function carveIslandCrest(cabinet, length, depth, walnut, glass, panes) {
  const wood = new THREE.MeshStandardMaterial({ map: walnut, color: 0xc1af9e, roughness: .60, emissive: 0x2e2823, emissiveIntensity:.40 });
  const cut = new THREE.MeshStandardMaterial({ map: walnut, color: 0xaa9b8c, roughness: .73, emissive: 0x292520, emissiveIntensity:.36 });
  const mesh = (geometry, material = wood) => {
    const m = new THREE.Mesh(geometry, material);
    m.castShadow = m.receiveShadow = true;
    return m;
  };
  const stock = (shape, thickness, bevel = .035) => {
    const g = new THREE.ExtrudeGeometry(shape, { depth: thickness, bevelEnabled: true,
      bevelThickness: bevel, bevelSize: bevel, bevelSegments: 2, curveSegments: 5 });
    g.translate(0, 0, -thickness / 2);
    return mesh(g, [wood, cut]);
  };
  // Each wire runs up one side of the leaf fan. Returning along its
  // reflection makes a single symmetrical sawn board with no centre seam.
  const edge = new THREE.CurvePath();
  let tip=new THREE.Vector2(0,0);
  function cutTo(x1,y1,x2,y2,x3,y3){
    const end=new THREE.Vector2(x3,y3);
    edge.add(new THREE.CubicBezierCurve(tip,new THREE.Vector2(x1,y1),
      new THREE.Vector2(x2,y2),end));tip=end;
  }
  cutTo(.47,.02,1.18,.02,1.72,0);
  cutTo(1.73,.20,1.34,.22,1.30,.62);
  cutTo(1.27,1.10,1.53,1.34,1.69,1.62);
  cutTo(1.82,1.86,1.78,2.14,1.62,2.35);
  cutTo(1.64,2.07,1.55,1.94,1.43,1.94);
  cutTo(1.58,2.28,1.54,2.57,1.30,2.73);
  cutTo(1.39,2.41,1.20,2.35,1.08,2.21);
  cutTo(.94,2.64,1.18,2.83,1.26,3.04);
  cutTo(1.38,3.33,1.23,3.52,1.07,3.57);
  cutTo(1.10,3.40,1.04,3.32,.96,3.29);
  cutTo(.96,3.58,.84,3.76,.66,3.83);
  cutTo(.72,3.56,.59,3.39,.47,3.28);
  cutTo(.41,3.62,.61,3.78,.55,4.05);
  cutTo(.52,4.20,.41,4.28,.31,4.31);
  cutTo(.38,4.07,.25,4.02,.16,3.95);
  cutTo(.24,4.23,.17,4.36,0,4.48);
  const halfEdge=edge.getPoints(7);
  const reflected=halfEdge.slice(1,-1).reverse().map(p=>new THREE.Vector2(-p.x,p.y));
  const crownShape=new THREE.Shape(halfEdge.concat(reflected));
  crownShape.closePath();
  // Elongated piercings follow the growth of the outer leaves. Leave
  // substantial webs between the cuts, especially at their lower ends.
  const cuts = [
    [[.29,.22],[.74,.25],[1.03,.63],[.94,.94],[.78,1.41],[.85,1.86],[.96,2.11],[.57,1.84],[.42,1.40],[.54,1.03],[.64,.67],[.39,.46],[.29,.22]],
    [[1.15,.65],[1.07,1.02],[.91,1.31],[1.04,1.62],[1.13,1.83],[1.33,1.94],[1.49,2.11],[1.38,1.80],[1.23,1.62],[1.19,1.40],[1.13,1.18],[1.27,.88],[1.15,.65]],
    [[.27,2.44],[.21,2.80],[.22,3.28],[.33,3.58],[.37,3.16],[.40,2.84],[.27,2.44]],
    [[.22,1.18],[.16,1.69],[.24,2.13],[.46,2.46],[.55,2.62],[.69,2.76],[.78,2.86],[.67,2.55],[.62,2.31],[.46,2.07],[.30,1.80],[.34,1.48],[.22,1.18]]
  ];
  for (const side of [-1,1]) for (const points of cuts) {
    const cx=points.reduce((sum,p)=>sum+p[0],0)/points.length;
    const curve=points.map(([x,y])=>[cx+(x-cx)*1.33,y]);
    const path=new THREE.Path();
    path.moveTo(side*curve[0][0],curve[0][1]);
    for(let i=1;i<curve.length;i+=3) path.bezierCurveTo(side*curve[i][0],curve[i][1],
      side*curve[i+1][0],curve[i+1][1],side*curve[i+2][0],curve[i+2][1]);
    path.closePath();crownShape.holes.push(path);
  }
  const crown = new THREE.Group();
  crown.add(stock(crownShape,.30,.027));
  // Model the convex ridges on both faces. Each starts within the board
  // and tapers back into the wood at the tip of the leaf.
  function leafRidge(points,width,rise) {
    const curve = new THREE.SplineCurve(points.map(([x,y])=>new THREE.Vector2(x,y)));
    const vertices=[],indices=[],uv=[];
    for(let i=0;i<=16;i++){
      const t=i/16, p=curve.getPoint(t), tangent=curve.getTangent(t);
      const breadth=width*(.05+.95*Math.pow(Math.sin(Math.PI*t),.74));
      for(let j=0;j<=6;j++){
        const u=j/3-1;
        const h=.149+rise*(1-Math.abs(u)**1.48)*Math.sin(Math.PI*t);
        vertices.push(p.x-u*breadth*tangent.y,p.y+u*breadth*tangent.x,h);
        uv.push(p.x*.35,p.y*.35);
        if(i&&j){const v=i*7+j;indices.push(v-8,v-1,v,v-8,v,v-7);}
      }
    }
    const geometry=new THREE.BufferGeometry();
    geometry.setAttribute('position',new THREE.Float32BufferAttribute(vertices,3));
    geometry.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
    geometry.setIndex(indices);geometry.computeVertexNormals();
    return geometry;
  }
  for(const [points,width,rise] of [
    [[[0,.15],[0,1.15],[0,2.05],[0,3.32],[0,4.29]],.17,.19],
    [[[.48,2.23],[.66,2.56],[.77,2.88],[.97,3.09],[1.19,3.40]],.138,.21],
    [[[.35,2.57],[.48,2.90],[.62,3.17],[.76,3.34],[.77,3.65]],.112,.17],
    [[[.12,3.19],[.16,3.62],[.33,3.88],[.45,4.14]],.092,.15],
    [[[.82,.18],[1.10,.52],[1.03,1.10],[.88,1.50],[.94,1.92],[1.36,2.38]],.115,.16],
    [[[.18,.58],[.32,1.09],[.37,1.68],[.53,2.05],[.78,2.32],[.86,2.86]],.114,.17]
  ]) {
    const geometry=leafRidge(points,width*.82,rise*.76);
    for(const face of [0,Math.PI])for(const sign of (points[0][0]===0?[1]:[-1,1])){
      const ridge=mesh(geometry);ridge.rotation.y=face;ridge.scale.x=sign;crown.add(ridge);
    }
  }
  // Lower scroll links sit in the same bottom rail as the tall carvings.
  // Give each volute a real pierced eye and a ridged lip on the cutting edge.
  const scroll = new THREE.Shape();
  scroll.moveTo(0,.02);
  scroll.bezierCurveTo(.41,.10,.78,.20,.96,.52);
  scroll.bezierCurveTo(1.10,.82,.97,1.18,.67,1.19);
  scroll.bezierCurveTo(.44,1.22,.35,1.04,.36,.88);
  scroll.bezierCurveTo(.55,1.02,.70,.98,.70,.83);
  scroll.bezierCurveTo(.69,.67,.52,.62,.38,.70);
  scroll.bezierCurveTo(.14,.79,.09,1.08,.21,1.31);
  scroll.bezierCurveTo(.38,1.63,.78,1.67,1.09,1.44);
  scroll.bezierCurveTo(1.36,1.22,1.32,.89,1.29,.60);
  scroll.bezierCurveTo(1.27,.41,1.44,.34,1.66,.48);
  scroll.bezierCurveTo(1.57,.30,1.50,.19,1.35,.17);
  scroll.lineTo(1.58,.015);scroll.closePath();
  const volute=stock(scroll,.24,.028);
  // Weber shows a pointed centre finial between the two pierced sprays.
  const finialShape=new THREE.Shape();
  finialShape.moveTo(-.94,0);
  finialShape.quadraticCurveTo(-.72,.38,-.56,.91);
  finialShape.quadraticCurveTo(-.26,1.79,0,2.31);
  finialShape.quadraticCurveTo(.26,1.79,.56,.91);
  finialShape.quadraticCurveTo(.72,.38,.94,0);
  finialShape.closePath();
  const finialCut=new THREE.Path();
  finialCut.moveTo(-.33,.32);
  finialCut.quadraticCurveTo(-.28,.86,0,1.56);
  finialCut.quadraticCurveTo(.28,.86,.33,.32);
  finialCut.closePath();
  finialShape.holes.push(finialCut);
  const finial=stock(finialShape,.27,.032);
  const vine = new THREE.Shape();
  vine.moveTo(0,.015);
  vine.bezierCurveTo(.82,.04,1.04,.41,1.63,.51);
  vine.bezierCurveTo(2.19,.62,2.36,.38,2.89,.28);
  vine.bezierCurveTo(3.12,.24,3.40,.28,3.64,.49);
  vine.bezierCurveTo(3.53,.16,3.29,.07,3.03,.07);
  vine.bezierCurveTo(2.49,.05,2.15,.39,1.68,.32);
  vine.bezierCurveTo(1.24,.27,.98,.04,.76,.015);vine.closePath();
  const trail=stock(vine,.19,.021);
  const baseY=19.43;
  const assembly=new THREE.Group();
  for(const [cx,cz,yaw,span] of [
    [-length/2,-.17,0,length],[-length/2,-depth+.17,Math.PI,length],
    [-.17,-depth/2,Math.PI/2,depth],[-length+.17,-depth/2,-Math.PI/2,depth]
  ]) {
    const side=new THREE.Group();side.position.set(cx,baseY,cz);side.rotation.y=yaw;assembly.add(side);
    const end=Math.abs(yaw)===Math.PI/2;
    const rail = mesh(new THREE.BoxGeometry(span-(end ? .73 : .09),.24,.39));
    rail.position.y=.11;side.add(rail);
    for(const sign of [-1,1]){
      const carving=crown.clone();carving.scale.set(.81,.90,1);carving.position.set(sign*span*.253,.205,0);
      side.add(carving);
      for(const [root,reach] of [[.011,.248],[.258,.217]]){
        const stem=trail.clone();stem.scale.x=sign*reach*span/3.64;
        stem.position.set(sign*span*root,.205,-.028);side.add(stem);
      }
      for(const [fraction,scale,direction] of [[.414,.82,-1],[.126,.65,1]]){
        const link=volute.clone();link.scale.set(sign*direction*scale,scale,1);
        link.position.set(sign*span*fraction,.20,0);side.add(link);
      }
    }
    const spear=finial.clone();spear.position.y=.205;side.add(spear);
  }
  // Reuse the cut boards and carved ridges across the full cornice.
  // Keep the reflection on the batch object so each instance transform
  // has positive determinant and its wood faces and shadows wind correctly.
  assembly.updateMatrixWorld(true);
  const batches=new Map();
  assembly.traverse(object=>{
    if(!object.isMesh)return;
    const reflected=object.matrixWorld.determinant()<0;
    const key=object.geometry.uuid+(reflected?' reflected':'');
    if(!batches.has(key))batches.set(key,{geometry:object.geometry,
      material:object.material,reflected,matrices:[]});
    batches.get(key).matrices.push(object.matrixWorld);
  });
  const mirror=new THREE.Matrix4().makeScale(-1,1,1);
  for(const {geometry,material,reflected,matrices} of batches.values()){
    const batch=new THREE.InstancedMesh(geometry,material,matrices.length);
    if(reflected)batch.scale.x=-1;
    matrices.forEach((m,i)=>batch.setMatrixAt(i,reflected?m.clone().premultiply(mirror):m));
    batch.castShadow=batch.receiveShadow=true;
    cabinet.add(batch);
  }
  // A separate narrow framed object leans over the far half of the long
  // rail in Weber 635. Its contents cannot be resolved. Fit the glazed
  // opening, stepped frame and retaining blocks to its observed rectangle.
  const panel = new THREE.Group();
  const panelWidth = 11.75, panelHeight = 6.20;
  panel.position.set(-length+panelWidth/2+.28,baseY+.17,-.64);
  panel.rotation.x=-.19;
  cabinet.add(panel);
  function timberMember(parent,x,y,z,w,h,d) {
    const member=mesh(new THREE.BoxGeometry(w,h,d));member.position.set(x,y,z);
    parent.add(member);return member;
  }
  for(const edge of [-1,1]){
    timberMember(panel,edge*(panelWidth-.21)/2,panelHeight/2,0,.21,panelHeight,.26);
    timberMember(panel,0,(panelHeight-.21)/2*(1+edge)+.105,0,panelWidth-.42,.21,.26);
    timberMember(panel,edge*(panelWidth-.50)/2,panelHeight/2,.106,.076,panelHeight-.42,.10);
    timberMember(panel,0,panelHeight/2+edge*(panelHeight-.50)/2,.106,panelWidth-.57,.076,.10);
    const foot=new THREE.Group();
    foot.position.set(panel.position.x+edge*(panelWidth/2-.22),baseY,panel.position.z+.02);
    cabinet.add(foot);
    timberMember(foot,0,.12,-.16,.51,.26,.92);
    const joint=new THREE.Vector3(0,2.1,-.38), heel=new THREE.Vector3(0,.17,-1.60);
    const midpoint=heel.clone().lerp(joint,.5);
    const brace=timberMember(foot,midpoint.x,midpoint.y,midpoint.z,.17,joint.distanceTo(heel),.19);
    brace.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),joint.sub(heel).normalize());
  }
  const backing=new THREE.MeshStandardMaterial({color:0x897f6f,roughness:.94});
  const inset=mesh(new THREE.BoxGeometry(panelWidth-.43,panelHeight-.43,.055),backing);
  inset.position.set(0,panelHeight/2,-.022);panel.add(inset);
  const glazing=new THREE.Mesh(new THREE.PlaneGeometry(panelWidth-.43,panelHeight-.43),glass);
  glazing.position.set(0,panelHeight/2,.068);panel.add(glazing);panes.push(glazing);
  // The shallow rebated back is visible from the opposite aisle.
  for(const x of [-panelWidth*.32,panelWidth*.32])
    timberMember(panel,x,panelHeight/2,-.091,.115,panelHeight-.27,.14);
}
