// Yerel deneme sunucuları: iki MQTT (9001,9002) + PeerServer (9003). KAYIP=0.1 ile paket kaybı.
const path=require('path').join(__dirname,'../node_modules/');const aedes=require(path+'aedes')(),http=require('http'),ws=require(path+'websocket-stream');const K=+process.env.KAYIP||0;
if(K)aedes.authorizeForward=(c,p)=>Math.random()<K?null:p;
for(const p of [9001,9002]){const s=http.createServer();ws.createServer({server:s},aedes.handle);s.listen(p,'127.0.0.1')}
const {PeerServer}=require(path+'peer');PeerServer({port:9003,path:'/',host:'127.0.0.1'});console.log('hazir');
