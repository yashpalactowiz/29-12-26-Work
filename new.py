import gzip
import json 
import os 
output_detail = []

with gzip.open("D:/Python/Data_exteract/440010_3NHJRHCBSM.json.gz",'rt',encoding='utf-8') as file:
    data = json.load(file)

with open("D:/Python/Data_exteract/data.json", 'wt', encoding="utf-8") as file:
    json.dump(data, file, indent=4)


def read_json():
    res = {'name': [],'brand':[]}
    # Display Name & brand
    path = data.get('data',[]).get('cards',[])
    for d in path:
       a = (d.get('card',{}).get('card',{}).get('gridElements',{}).get('infoWithStyle',{}).get('items',[]))
       for i in a:
            name = i.get('displayName')
            brand = i.get('brand')
            temp = i.get('variations',[])
            for j in temp:
                skid = j.get('skuId',None)
                spinId = j.get('spinId',None)
                cat = j.get('category',{})
                subcat = j.get('subCategoryType',{})
                media = []
                me = j.get('medias',[])
                for m in me:
                        idd = m.get('id',None)
                        media.append(idd)
                rating_obj = j.get('rating', {}) or {}
                rvalue = rating_obj.get('value')
                rcount = rating_obj.get('count')
                var = [] 
                var.append(skid)
                ra = []
                ra.append(rvalue)
                ra.append(rcount)
                mrp=j.get('price',{}).get('mrp',{}).get('units',{})
                currence_code = j.get('price',{}).get('mrp',{}).get('currencyCode',{})
                oprice = j.get('price',{}).get('offerPrice',{}).get('units',{})
                dis = j.get('price',{}).get('discountValue',{}).get('units',{})
    
                output_detail.append({
                    'name': name,
                    'brand': brand,
                    'variant' : {'skid':skid,'spinId' : spinId},
                    'MRP' : mrp,
                    'Offer_Price' : oprice,
                    'Discount' : dis,
                    'currence_code' : currence_code,
                    'category' : cat,
                    'subCategoryType' : subcat,
                    'Medias' : media,
                    'Rating' : {'Rating_Value' : rvalue,'Rating_count' : rcount},
                })
    dir = {'items':output_detail}
    with open("D:/Python/Data_exteract/Dog_output.json","w",encoding="utf-8") as file:
         json.dump(dir, file, indent=4)
    #print(output_detail)
    

   
    
read_json ()

