import json

with open("Excep_tuple.json", "r") as Excep:
    E_onlyI=json.load(Excep)

with open("Excep_plus_NonI_tuple.json", "r") as ExcepAndNonI:
    E_NonI_incl=json.load(ExcepAndNonI)




NonISymlist=[]

for x in E_NonI_incl:
    if x not in E_onlyI:
        NonISymlist.append(x) #The list NonISymlist contains (index, manifold, cusp number, default isomorphism signature) where for (manifold, cusp), the corresponding cusp-circle packing
#of the complex plane may have required order $3$ symmetries centered at horocenters not corresponding to that cusp (i.e. Free_rot_strng_NonI_incl returns true for this pair, however this
#pair does not belong to \mathcal{E})

if __name__ == "__main__":
    for x in NonISymlist:
        print(x)
    print(len(NonISymlist))


with open("NonI_cases.json", "w+") as nonicases:
    json.dump(NonISymlist, nonicases) # export list NonISymlist as "NonI_cases.json"
