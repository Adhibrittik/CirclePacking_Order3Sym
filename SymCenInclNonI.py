
from math import sqrt, ceil
import snappy
from TwoCentroids import Cos_angle, R_1, R_2, Include
import Tetrahedral_hlgy_link
import json

k0=1/sqrt(sqrt(3))


def Centroid_strng_NonI_incl(h,S,v,d):
    '''returns a set E whose elements
 
    are centroids of triangles with h as a vertex and two other vertices from S such that
    (1) the sides incident to h make an angle of pi/3 or 2 pi/3 at h, 
    (2) have the same length bounded by k0*sqrt(v) and
    (3) the distance between its centroid and vertex h is bounded above by d/3'''
    L=list(S)
    E=set()
    for x in range(len(L)):
        if 0.005<abs(L[x]-h)<k0*sqrt(v)+0.005:
            for y in range(x+1,len(L)):
                if abs(abs(L[y]-h)-abs(L[x]-h))<0.005 and abs(Cos_angle(L[x]-h,L[y]-h)-0.5)<0.005 and abs(-2*h+L[x]+L[y])/3<(d/3)+0.005: E.add((h+L[x]+L[y])/3)
    return E

def Free_rot_strng_NonI_incl(M,i):
    '''For manifold M and cusp i, if this function returns False then there is no W_{(3,3,3)} wallpaper group
    of symmetries of the $i$-circle packing of the complex plane satisfying Theorem 5.2 of the paper.
    If it returns True, the $i$-circle packing might have such a  W_{(3,3,3)} wallpaper group of symmetries (whose rotational symmetry centers are allowed to be at non-i horocenters)
    but it is not guranteed - in other words inconclusive.'''
    c=M.cusp_neighborhood()
    c.set_displacement(c.reach(i),i)#Put ith cusp at infinity and maximizes ith cusp
	
    vol,mer,lon=c.volume(i),c.translations(i)[0],c.translations(i)[1]#sets up the cusp volume and meridianal and longitudinal translations for i-th cusp
    d,hei=max(abs(mer), abs(lon), abs(mer+lon), abs(mer-lon)),abs(mer)*sqrt(1-pow(Cos_angle(mer,lon),2))#d=maximal length between 2 points in i-cusp parallelogram, hei=height of i-cusp parallelogram
	
    H_circ_cen={x['center'] for x in c.horoballs(cutoff=0.9, which_cusp=i, full_list=True, high_precision=False) if x['index']==i}#set of horocenters of full sized i-horoballs

    #H_diff_cen={x['center'] for x in c.horoballs(cutoff=0.1,which_cusp=i,full_list=True, high_precision=False) if x['index']!=i}#set of horocenters of (large number of) non i-horoballs 

    h=list(H_circ_cen)[0]#choosing the center of a circle in the i-cicle packing: so h here is the c_0 of Proposition 7.4
    k_h_sm=ceil(((11/7)*d+1)/hei)#this is k_h(x) from Section 7 where x=4/7 
    k_sm=ceil(k_h_sm*abs(mer)*abs(Cos_angle(mer,lon))/abs(lon))#this is k(x) from Section 7 where x=4/7
    k_l_sm=ceil(((11/7)*d+1)/abs(lon))#this is k_l(x) from Section 7 where x=4/7
    k_h_la=ceil((d*((8/3)+ k_h_sm+k_sm+k_l_sm)+1)/hei)#this is k_h(x) from Section 7 where x=5/3+k_h(4/7)+k(4/7)+k_l(4/7)
    k_la=ceil(k_h_la*abs(mer)*abs(Cos_angle(mer,lon))/abs(lon))#this is k(x) from Section 7 where x=5/3+k_h(4/7)+k(4/7)+k_l(4/7)
    k_l_la=ceil((d*((8/3)+k_h_sm+k_sm+k_l_sm)+1)/abs(lon))#this is k_l(x) from Section 7 where x=5/3+k_h(4/7)+k(4/7)+k_l(4/7)
	
    H_small={x+p*mer+q*lon for x in H_circ_cen for p in range(-k_h_sm, k_h_sm+1) for q in range(-k_sm-k_l_sm, k_sm+k_l_sm+1)}#this is C_P(x) from Proposition 7.4 where x=4/7
    H_large={x+p*mer+q*lon for x in H_circ_cen for p in range(-k_h_la, k_h_la+1) for q in range(-k_la-k_l_la, k_la+k_l_la+1)}#this is C_P(x) from Proposition 7.4 where x=5/3+k_h(4/7)+k(4/7)+k_l(4/7)
    #H_diff={x+p*mer+q*lon for x in H_diff_cen for p in range(-k_h_sm,k_h_sm+1) for q in range(-k_sm-k_l_sm, k_sm+k_l_sm+1) if abs(x+p*mer+q*lon-h)<(d/3)+0.005}
    #this is an extended collection of horocenters of non i-horoballs 
	
    exist_free_rot_NonI_incl=False
    H_free_rot_NonI_incl=set()
    E=Centroid_strng_NonI_incl(h,H_small,vol,d)#this contains elements of E_strong from Proposition 7.4

    for x in E:
        r=True
        for y in H_small:
            if Include(R_1(x,y),H_large)==False or Include(R_2(x,y),H_large)==False:
                r=False
                break
        if r==True and Include(x, H_free_rot_NonI_incl)==False: H_free_rot_NonI_incl.add(x) 
        if len(H_free_rot_NonI_incl)>1:
            exist_free_rot_NonI_incl=True
            break
    '''This loop checks whether order 3 rotations R_1 and R_2 centering around members of E send elements of H_small to H_large. If yes, we add them to the set H_free_rot_NonI_incl.
    When H_free_rot_NonI_incl has 2 elements, we stop the loop. Otherwise, we keep checking for elements in E.
    If H_free_rot_NonI_incl does not have two elements, Free_rot_strng_NonI_incl returns False, otherwise it returns True'''

    return (exist_free_rot_NonI_incl)



Excep_plus_NonI=[]

for M in Tetrahedral_hlgy_link.K_hlgy_lk:
    for i in Tetrahedral_hlgy_link.Cusp_list_full_isom(M):
        print('Check now:', (M,i))
        if Free_rot_strng_NonI_incl(M,i)==True:
            Excep_plus_NonI.append((Tetrahedral_hlgy_link.K_hlgy_lk.index(M),M.name(),i,M.triangulation_isosig(decorated=False)))
            print((Tetrahedral_hlgy_link.K_hlgy_lk.index(M),M.name(),i,M.triangulation_isosig(decorated=False)), "Gives True")

# Excep_plus_NonI contains (index, manifold, cusp number, default isomorphism signature) where (manifold, cusp) belongs to \mathcal{E} or the corresponding cusp-circle packing
#of the complex plane may have required order $3$ symmetries centered at horocenters not corresponding to that cusp. 

            
print(' ')
print(Excep_plus_NonI)
print(' ')

with open("Excep_plus_NonI_tuple.json", "w+") as ExcepAndNonI:
    json.dump(Excep_plus_NonI, ExcepAndNonI) # export list Excep_plus_NonI as "Excep_plus_NonI_tuple.json" file
















             
     






