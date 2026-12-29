import gzip
import os
import json
all_items = []
zip_path = "D:/Python/Data_exteract/PAGESAVE/PAGESAVE"
final_path = "D:/Python/Data_exteract/all_zips_output.json"

def read_json(data):
    output_detail = []
    path = data.get('data', {}).get('cards', [])
    for d in path:
        a = (d.get('card', {}).get('card', {}).get('gridElements', {}).get('infoWithStyle', {}).get('items', []))
        for i in a:
            name = i.get('displayName')
            brand = i.get('brand')
            temp = i.get('variations', [])
            
            for j in temp:
                skid = j.get('skuId')
                spinId = j.get('spinId')
                cat = j.get('category')
                subcat = j.get('subCategoryType')
                
                media = []
                me = j.get('medias',[])
                for m in me:
                    idd = m.get('id',None)
                    media.append(idd)
                
                rating_obj = j.get('rating') or {}
                rvalue = rating_obj.get('value')
                rcount = rating_obj.get('count')
                
                price_obj = j.get('price') or {}
                mrp_obj = price_obj.get('mrp') or {}
                mrp = mrp_obj.get('units')
                currence_code = mrp_obj.get('currencyCode')
                oprice = (price_obj.get('offerPrice') or {}).get('units')
                dis = (price_obj.get('discountValue') or {}).get('units')

                output_detail.append({
                    'name': name,
                    'brand': brand,
                    'variant': {'skid': skid, 'spinId': spinId},
                    'MRP': mrp,
                    'Offer_Price': oprice,
                    'Discount': dis,
                    'currence_code': currence_code,
                    'category': cat,
                    'subCategoryType': subcat,
                    'Medias': media,
                    'Rating': {'Rating_Value': rvalue, 'Rating_count': rcount},
                })
                
    return output_detail
# mian program
for folder in os.listdir(zip_path):
    file_path = os.path.join(zip_path,folder)
    try:
        path = f"{file_path}"
        with gzip.open(path, 'rt', encoding='utf-8') as file:
            data = json.load(file)
        file_data = read_json(data)
        all_items.append(file_data)
    except Exception as e:
        print("Error : ",e)

final_data = {'Total Items : ':all_items}

with open(final_path, 'wt', encoding='utf-8') as out_file:
    json.dump(final_path, out_file, indent=4, ensure_ascii=False)
