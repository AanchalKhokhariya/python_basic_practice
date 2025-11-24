import json

Json = """{ 
   "company":{ 
      "employee":{ 
         "name":"emma",
         "payble":{ 
            "salary":7000,
            "bonus":800
         }
      }
   }
}"""

try:
    a = json.loads(Json)
    print(a["company"]["employee"]["payble"]["salary"])
    
except json.JSONDecodeError as e:
    print("Error in decode",{e})