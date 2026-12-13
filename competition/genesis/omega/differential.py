import ctypes as c, json,random
from pathlib import Path
from tokenizers import Tokenizer
lib=c.CDLL('/direct.so')
P=c.c_void_p
I=c.c_int
S=c.c_size_t
B=c.c_bool
for name,args,out in [('open_tokenizer_bytes',[P,S,B],P),('tokenize',[P,P,S,P,S,P,S,S,S,I,I,B],P),('offsets_ptr',[P],c.POINTER(I)),('values_ptr',[P],c.POINTER(I)),('free_output',[P],None),('close_tokenizer',[P],None)]:
 fn=getattr(lib,name);fn.argtypes=args;fn.restype=out
for family in ('glimmer','mistral'):
 data=Path('/'+family+'.json').read_bytes()
 ref=Tokenizer.from_str(data.decode());ref.no_padding();ref.no_truncation()
 rng=random.Random(111)
 tests=['\t','A\0B','👨‍👩‍👧 한국어 १२३\n','x'*321]+[t['content']+' ok!' for t in json.loads(data)['added_tokens']]+[''.join(rng.choices(" ABCab1'\r\n \tñβॐ\u0300🚀123学",k=rng.randrange(1,140))) for i in range(1500)]
 for special in (True,False):
  ref.encode_special_tokens=special
  h=lib.open_tokenizer_bytes(data,len(data),special); assert h
  raw=[s.encode() for s in tests];off=[0]
  for b in raw:off.append(off[-1]+len(b))
  arr=(I*len(off))(*off);buf=b''.join(raw)
  out=lib.tokenize(h,arr,len(off),buf,len(buf),None,0,0,len(raw),-1,7,True);assert out
  o=lib.offsets_ptr(out);v=lib.values_ptr(out)
  for i,t in enumerate(tests):
   assert v[o[i]:o[i+1]]==ref.encode(t,add_special_tokens=False).ids+[7],(family,special,i)
  print(family,special,len(tests))
  lib.free_output(out);lib.close_tokenizer(h)
