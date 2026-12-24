# Boyanmış takımları oyun için tek diziye çevirir: köşe, normal, teğet, uv, kemik, ağırlık
import sys; sys.path.insert(0,'/home/user/yeni/atolye')
from agirliklar import *
CIKTI='/home/user/yeni/cikti/'
def iskeletYaz():
    """53 kemik + 6 burulma kemiği: ad, ebeveyn, dinlenme matrisi (dünya)"""
    temiz(); v=govdeKur(); o=iskelet(v); K=kemikler(); M=np.zeros((len(K),4,4)); P=np.full(len(K),-1); uc=np.zeros((len(K),3))
    for i,k in enumerate(K[:-len(TWIST)]):
        b=o.data.bones[k]; M[i]=np.array(b.matrix_local); uc[i]=np.array(b.tail_local); P[i]=K.index(b.parent.name) if b.parent else -1
    for s,m in (('l',1),('r',-1)):
        J=KOL*np.array([m,1,1]); i=K.index('upperarm_'+s); j=K.index('upperarm_twist_'+s); M[j]=M[i]; P[j]=K.index('clavicle_'+s); uc[j]=uc[i]
        i=K.index('lowerarm_'+s); j=K.index('lowerarm_twist_'+s); M[j]=M[i]; M[j][:3,3]=(J[1]+J[2])/2; P[j]=i; uc[j]=uc[i]; h=K.index('lowerarm_orta_'+s); M[h]=M[j]; P[h]=i; uc[h]=uc[i]
    np.savez(CIKTI+'iskelet.npz',ad=np.array(K),ebeveyn=P,M=M,uc=uc); print('iskelet',len(K)); return v
def orguYaz(kim):
    K=kemikler(); S={}
    for g in ('ust','alt','yelek'):
        temiz()
        with bpy.data.libraries.load(CIKTI+f'{kim}_{g}.blend') as (a,b): b.objects=[q for q in a.objects if q.startswith(kim+'_')]
        o=b.objects[0]; bpy.context.scene.collection.objects.link(o); m=o.data; m.calc_loop_triangles(); m.calc_tangents(uvmap='UVMap'); nl=len(m.loops); lv=np.empty(nl,np.int32); m.loops.foreach_get('vertex_index',lv); co=noktalar(o); uv=np.empty(nl*2,np.float32); m.uv_layers['UVMap'].uv.foreach_get('vector',uv); uv=uv.reshape(-1,2); nr=np.empty(nl*3,np.float32); m.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3); tg=np.empty(nl*3,np.float32); m.loops.foreach_get('tangent',tg); tg=tg.reshape(-1,3); bs=np.empty(nl,np.float32); m.loops.foreach_get('bitangent_sign',bs); lt=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('loops',lt)
        W=np.zeros((len(co),len(K)),np.float32); gi=[K.index(q.name) for q in o.vertex_groups]
        for q in m.vertices:
            for e in q.groups: W[q.index,gi[e.group]]=e.weight
        i=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,i,1); w/=np.maximum(w.sum(1,keepdims=True),1e-9)
        A=np.concatenate([lv[:,None].astype(np.float32),np.round(uv*8192),np.round(nr*127),np.round(tg*31),bs[:,None]],1); _,ilk,ters=np.unique(A,axis=0,return_index=True,return_inverse=True); ters=ters.ravel(); d=lv[ilk]
        S.update({g+'_p':co[d],g+'_n':nr[ilk],g+'_t':np.c_[tg[ilk],bs[ilk]],g+'_uv':uv[ilk],g+'_k':i[d].astype(np.uint8),g+'_w':w[d],g+'_f':ters[lt].reshape(-1,3)}); print(kim,g,len(ilk),'köşe',len(lt)//3,'üçgen, ağırlıksız',int((W.sum(1)<.5).sum()),flush=True)
    np.savez(CIKTI+f'oyun_{kim}.npz',**S)
if __name__=='__main__':
    for a in sys.argv[1:]: iskeletYaz() if a=='iskelet' else orguYaz(a)
