from datetime import datetime
from heapq import heappush, heappop
from copy import deepcopy

def to_min(v):
 h,m=map(int,v.split(":")); return h*60+m
def to_clock(v):
 v%=1440; return f"{v//60:02d}:{v%60:02d}"
def status(delay):
 return "Severely delayed" if delay>=45 else "Delayed" if delay>=15 else "Minor delay" if delay>0 else "On time"

def analyse_connections(state):
 trains={t["id"]:t for t in state["trains"]}; out=[]
 for c in state["connections"]:
  a,b=trains.get(c["incoming_train"]),trains.get(c["connecting_train"])
  if not a or not b: continue
  arrival=to_min(a["arrival"])+a["delay_min"]
  departure=to_min(b["departure"])+b["delay_min"]
  buffer=departure-arrival; required=c["min_transfer_min"]
  risk="missed" if buffer<0 else "critical" if buffer<required else "at_risk" if buffer<required+10 else "safe"
  label={"missed":"Connection missed","critical":"Critical connection","at_risk":"Connection at risk","safe":"Connection protected"}[risk]
  out.append({**c,"incoming_name":a["name"],"connecting_name":b["name"],"incoming_arrival":to_clock(arrival),"connecting_departure":to_clock(departure),"available_buffer_min":buffer,"required_buffer_min":required,"risk":risk,"risk_label":label,"passengers_affected":c["passengers"] if risk!="safe" else 0})
 return out

def propagate_delay(state,train_id,delay_min):
 t=next((x for x in state["trains"] if x["id"]==train_id),None)
 if not t: raise ValueError("Unknown train ID")
 if not 0<=delay_min<=360: raise ValueError("Delay must be between 0 and 360 minutes")
 old=t["delay_min"]; t["delay_min"]=delay_min; t["status"]=status(delay_min)
 event={"id":f"EVT-{datetime.now().strftime('%H%M%S%f')}","type":"DELAY_UPDATE","train_id":train_id,"train_name":t["name"],"previous_delay_min":old,"delay_min":delay_min,"message":f'{t["name"]} delay updated from {old} to {delay_min} minutes',"created_at":datetime.now().isoformat(timespec="seconds")}
 state["events"].insert(0,event); state["events"]=state["events"][:40]; state["last_updated"]=event["created_at"]
 return event

def find_alternatives(state,origin,destination):
 graph={}
 for e in state["edges"]:
  graph.setdefault(e["from"],[]).append((e["to"],e["minutes"],e["service"]))
  graph.setdefault(e["to"],[]).append((e["from"],e["minutes"],e["service"]))
 if origin==destination:return []
 heap=[(0,origin,[origin],[])]; found=[]; best={}
 while heap and len(found)<3:
  cost,node,path,services=heappop(heap)
  if node==destination:
   found.append({"stations":path,"total_minutes":cost,"services":services}); continue
  if cost>best.get(node,float("inf"))+300:continue
  best[node]=min(cost,best.get(node,float("inf")))
  for nxt,w,service in graph.get(node,[]):
   if nxt not in path:heappush(heap,(cost+w,nxt,path+[nxt],services+[service]))
 return found

def build_snapshot(state):
 connections=analyse_connections(state); delayed=[t for t in state["trains"] if t["delay_min"]>0]; risk=[c for c in connections if c["risk"]!="safe"]
 return {**deepcopy(state),"connections_analysis":connections,"metrics":{"total_trains":len(state["trains"]),"delayed_trains":len(delayed),"at_risk_connections":len(risk),"affected_passengers":sum(c["passengers_affected"] for c in risk),"network_health":max(0,100-len(delayed)*8-len(risk)*12)}}
