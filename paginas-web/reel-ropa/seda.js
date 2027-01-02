// Seda nacarada: dibuja una tela que cruza la pantalla (fragment shader)
const SEDA=(()=>{const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const gl=cv.getContext('webgl2',{premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false});
const fs=`#version 300 es
precision highp float;out vec4 o;uniform float X,W,t,am,dir,em,ti,lz,gr,rv;uniform sampler2D tx;
float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float H(vec2 p){vec2 q=p+vec2(.34*ns(p*1.3+vec2(0,t*.35)),.30*ns(p*1.1+vec2(9.,t*.28)));
float a=q.x*.55+q.y*.20;float h=.5*ns(vec2(a*6.5+t*.25,q.y*1.1))+.27*ns(vec2(a*13.+3.,q.y*1.9+t*.3))+.085*ns(vec2(a*27.,q.y*3.2));return h*gr;}
void main(){vec2 uv=gl_FragCoord.xy/1920.;vec2 c=uv-vec2(.28125,.5);float an=dir;vec2 D=vec2(cos(an),sin(an)),N=vec2(-D.y,D.x);float d=dot(c,D),v=dot(c,N);
float wv=am*(.5*sin(v*5.+t*3.1)+.28*sin(v*11.-t*4.3)+.16*sin(v*19.+t*5.));float wv2=am*(.5*sin(v*4.3+1.7+t*2.7)+.3*sin(v*9.7+t*3.9)+.14*sin(v*21.-t*4.));
float e1=d-X-wv,e2=X+W+wv2-d,e=min(e1,e2);float sh=smoothstep(.075,0.,-e)*.30;if(e<-.08){o=vec4(0);return;}
vec2 p=vec2(d-X,v);float k=.0025;vec2 tc=vec2(uv.x/.5625,uv.y);if(ti>0.)tc-=(X+W*.5)*ti*vec2(D.x/.5625,D.y);float M=smoothstep(rv,rv-.22,tc.x);
float h0=H(p),hx=H(p+vec2(k,0)),hy=H(p+vec2(0,k));vec2 g=vec2(hx-h0,hy-h0)/k;
vec2 px=vec2(1.5/1080.,1.5/1920.);float T=texture(tx,tc).r*M;if(em>0.){g=mix(g,g*.55,.6);vec2 gt=vec2(texture(tx,tc+vec2(px.x,0)).g-texture(tx,tc-vec2(px.x,0)).g,texture(tx,tc+vec2(0,px.y)).g-texture(tx,tc-vec2(0,px.y)).g);g+=vec2(dot(gt,D),dot(gt,N))*13.*em*M;}
float cu=smoothstep(.05,0.,e);g+=vec2(e1<e2?-1.:1.,0)*cu*1.3;
vec3 n=normalize(vec3(-g*.62,1.));vec3 L=normalize(vec3(-.5,.62,.62));float df=dot(n,L)*.5+.5;
float s1=pow(max(dot(n,normalize(L+vec3(0,0,1))),0.),18.),s2=pow(max(dot(n,normalize(vec3(.72,.15,1.))),0.),26.);
vec3 b=mix(vec3(.55,.49,.49),vec3(.93,.90,.885),smoothstep(.28,.93,df));b+=vec3(1.,.985,.97)*s1*.25+vec3(.90,.93,1.)*s2*.12;
b+=.026*vec3(sin(n.x*7.+h0*6.),sin(n.x*7.+h0*6.+2.1),sin(n.x*7.+h0*6.+4.2))*(1.-.5*s1);
float LX=(uv.x-.28125)+(uv.y-.5)*.35-lz;b+=exp(-LX*LX*90.)*(.10+T*.55)*step(-5.,lz)*vec3(1.);
if(em>0.)b=mix(b,b*vec3(.60,.54,.53),T*.62*em);
b*=mix(1.,.80,cu);float a=smoothstep(-.0012,.0012,e);o=vec4(min(b,1.)*a+vec3(.30,.24,.24)*sh*(1.-a),a+sh*(1.-a));}`;
const mk=(ty,s)=>{const q=gl.createShader(ty);gl.shaderSource(q,s);gl.compileShader(q);if(!gl.getShaderParameter(q,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(q);return q};
const pr=gl.createProgram();gl.attachShader(pr,mk(gl.VERTEX_SHADER,`#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}`));gl.attachShader(pr,mk(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);gl.useProgram(pr);
const U={};for(const k of['X','W','t','am','dir','em','ti','lz','gr','rv','tx'])U[k]=gl.getUniformLocation(pr,k);const TX={};
return{cv,tex(name,draw){const m=document.createElement('canvas');m.width=1080;m.height=1920;const a=m.getContext('2d');a.fillStyle='#000';a.fillRect(0,0,1080,1920);const b=document.createElement('canvas');b.width=1080;b.height=1920;const x=b.getContext('2d');x.fillStyle='#fff';x.textAlign='center';draw(x);
// r = letra nítida, g = relieve suave
const s=document.createElement('canvas');s.width=1080;s.height=1920;const y=s.getContext('2d');y.filter='blur(5px)';y.drawImage(b,0,0);const A=x.getImageData(0,0,1080,1920),B=y.getImageData(0,0,1080,1920);for(let i=0;i<A.data.length;i+=4){A.data[i]=A.data[i+3];A.data[i+1]=B.data[i+3];A.data[i+2]=0;A.data[i+3]=255}
const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,A);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);for(const w of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,w,gl.CLAMP_TO_EDGE);TX[name]=t},
draw(u){gl.viewport(0,0,1080,1920);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);if(u.tx)gl.bindTexture(gl.TEXTURE_2D,TX[u.tx]);for(const k in U)if(k!='tx')gl.uniform1f(U[k],u[k]??({am:.05,gr:1,lz:-9,rv:9})[k]??0);gl.drawArrays(gl.TRIANGLES,0,3)}}})();
