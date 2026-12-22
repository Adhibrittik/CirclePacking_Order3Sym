import regina
import E_split
import NonISym
from SigToSeq import Des_seq, Cusp_info, Mfd_cusp_index
from TestForCovers import CuspSeqs, Covers, CuspCovers
'''The utilities SigToSeq.py and TestForCovers.py are hosted in the url "https://github.com/Adhibrittik/orb_triangulation_tetrahedral" '''

O4=[0,1,1,0,1,0,0,2,3,2,2,1,2,3,3,3]
O5=[0,1,2,3,2,2,0,2,1,0,1,1,4,3,3,0,3,4,4,4]
O6_0=[0,0,0,1,2,3,3,0,1,4,4,2,4,1,1,3,3,2,2,5,5,5,5,4]
O8_0=[0,1,2,1,2,3,0,0,1,0,4,2,4,5,1,4,3,2,5,3,5,4,3,6,7,6,6,5,6,7,7,7]
O8_1=[0,1,2,2,2,3,0,1,1,0,4,0,4,5,1,4,3,2,5,3,5,4,3,6,7,6,6,5,6,7,7,7]
#The destination sequences of the orbifolds O^4, O^5, O^6_0, O^8_0 and O^8_1
#from the in-preparation work of DeBlois, Ekanayake, Fincher, Gharagozlou, Gaona and Mondal.
#These can be found in Table 2 on p. 100 of Gaona's Thesis (http://d-scholarship.pitt.edu/43411/)

O=[('O^4',O4), ('O^5',O5), ('O^6_0',O6_0),('O^8_0',O8_0), ('O^8_1',O8_1)]


def Bad6SymmCovers(sig, mfd_cusp):
    '''Using functions from TestForCovers.py, this Bad6SymmCovers function returns the list of all lists of the form
    [orb,cusp] where orb is in O and cusp is one of orb's cusps such that
    there is an orienation and triangulation preserving orbifold cover from the orbifold triangulation
    obtained from the tetrahedral manifold trianuglation given by isomorphism signature `sig' to the orbifold orb
    so that mfd_cusp is the sole pre-image of cusp.'''
    t=Triangulation3(sig)
    DS=Des_seq(t)#orbifold destination sequence of the tetrahedral triangulation corresponding to isomorphism signature `sig'
    covered_orb=[]
    for orb in O:
        if len(Covers(DS,orb[1]))>0:
            Coverlist=Covers(DS,orb[1])
            orb_cusps=CuspSeqs(orb[1])
            for c in Coverlist:
               for cusp in orb_cusps:
                   pre_image=[]
                   for n in list(range(len(CuspCovers(c, CuspSeqs(DS), CuspSeqs(orb[1]))))):
                       if CuspCovers(c, CuspSeqs(DS), CuspSeqs(orb[1]))[n][1]==cusp:
                           pre_image.append(CuspCovers(c, CuspSeqs(DS), CuspSeqs(orb[1]))[n][0])#Collecting the pre-images of cusp under the cover c  
                   if len(pre_image)==1 and Mfd_cusp_index(t,pre_image[0][0])==mfd_cusp:#checking if there is only one such pre-image and if that is equal to mfd_cusp
                       covered_orb.append([orb, cusp])#Collecting all covers to an orbifold in O so that mfd_cusp is the only cusp that maps to its image cusp
                   
    return covered_orb

E3_indices=[160, 167, 172, 175, 301, 331, 333, 334, 335, 336]
E2=[]
E23=E_split.E2E3

for i in range(882):
    for x in E23:
        if i==x[0] and x[0] not in E3_indices:
            E2.append(x)
#This loops prepares the list E2 of 4-tuples corresponding to
#the pairs (M,i) in \mathcal{E}_2. A 4-tuple in E2 corresponding to
#(M,i) is of the form: (index of M in K_hlgy_lk, name of M, i, default isomorphism signature of M)

print("Checking pairs in E2 for required covers to orbifolds in O")            
for M in E2:
    print((M[0],M[1],M[2],Bad6SymmCovers(M[3],M[2])))


sig98_2='svvLLAwzPQQAQfgigkomppqmnpnoqrrraaaaaaaaaaaaaaaaaaa'
sig633_2='yvvLLAwzzMQALMQAQfgigkomrmqrqpsttwvwuvuxxxaaaaaaaaaaaaaaaaaaaaaaaaa'
sig634_2='yvvLLPvzPAAAQvQQQfgfinqopopostqruvvxxwwvxwaaaaaaaaaaaaaaaaaaaaaaaaa'
sig645_1='yvvLLLvLLMPQQQMPQhjlqsopsuroqvrotptvwwxxwxaaaaaaaaaaaaaaaaaaaaaaaaa'
#Destination sequences of non-default tetrahedral decompositions of
#otet18_00028, otet24_00259, otet24_00260 and otet24_00290 respectively,
#obtained from the url: https://arxiv.org/src/1502.00383v2/anc/data/namedIsometricOrientableTetrahedralTessellations_up_to_25.txt

NondefaultSigs=[('sig98_2',sig98_2), ('sig633_2', sig633_2), ('sig634_2',sig634_2), ('sig645_1', sig645_1)]

print("Checking if non-default triangulations corresponding to K_hlgy_lk indices 98, 633, 634 and 645 have required covers to orbifolds in O")            
for sig in NondefaultSigs:
    for c in [0,1,2,3]:
        print(sig[0], c, Bad6SymmCovers(sig[1],c))


print("Checking if pairs in \mathcal{N}_{NonI} have required covers to orbifolds in O")
for M in NonISym.NonISymlist:
    print((M[0],M[1],M[2],Bad6SymmCovers(M[3],M[2])))

    
    

