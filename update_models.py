import urllib.request,json,datetime
models=[('Qwen3 Abliterated','huihui-ai'),('Dolphin','cognitivecomputations'),('Hermes','NousResearch')]
out={'updated':datetime.date.today().isoformat(),'models':[{'name':n,'org':o} for n,o in models]}
open('models.json','w').write(json.dumps(out,ensure_ascii=False,indent=2))
print(out)
