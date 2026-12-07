'use strict';
(()=>{
 const select=document.getElementById('answer-id'),run=document.getElementById('run'),stop=document.getElementById('stop'),status=document.getElementById('status'),response=document.getElementById('response'),events=document.getElementById('events');
 let controller=null;run.disabled=false;status.textContent='Ready. Only a public answer ID will be sent.';
 stop.addEventListener('click',()=>controller?.abort());
 run.addEventListener('click',async()=>{
  run.disabled=true;stop.disabled=false;response.textContent='';events.textContent='';status.textContent='Running public lookup…';controller=new AbortController();
  let opened=false,finished=false,message=null,closed=false,snapshot=false,bytes=0;
  const id=()=>globalThis.crypto?.randomUUID?.()||'demo-'+Date.now()+'-'+Math.random().toString(36).slice(2);
  const input={threadId:id(),runId:id(),protocolVersion:'1.0',messages:[{id:id(),role:'user',content:select.value}]};
  const timer=setTimeout(()=>controller?.abort(),15000);
  try{
   const r=await fetch('/api/ag-ui/v1/run',{method:'POST',headers:{'Content-Type':'application/json','Accept':'text/event-stream'},credentials:'omit',cache:'no-store',body:JSON.stringify(input),signal:controller.signal});
   if(!r.ok||!r.headers.get('content-type')?.startsWith('text/event-stream')||!r.body)throw Error('HTTP '+r.status+' or invalid stream');
   const reader=r.body.getReader(),decoder=new TextDecoder('utf-8',{fatal:true});let buffer='';
   function consume(frame){const data=frame.split('\n').filter(l=>l.startsWith('data:')).map(l=>l.slice(5).replace(/^ /,'')).join('\n');if(!data)return;const e=JSON.parse(data);if(finished)throw Error('Event after terminal');events.textContent+=e.type+'\n';
    if(!opened){if(e.type!=='RUN_STARTED'||e.threadId!==input.threadId||e.runId!==input.runId||e.protocolVersion!=='1.0')throw Error('Invalid run start');opened=true;return;}
    switch(e.type){case 'STATE_SNAPSHOT':if(snapshot||message||!e.snapshot||!['matched','no_match'].includes(e.snapshot.status))throw Error('Invalid state');snapshot=true;break;
      case 'TEXT_MESSAGE_START':if(!snapshot||message||typeof e.messageId!=='string')throw Error('Invalid message start');message=e.messageId;break;
      case 'TEXT_MESSAGE_CONTENT':if(!message||closed||e.messageId!==message||typeof e.delta!=='string')throw Error('Invalid message content');response.textContent+=e.delta;break;
      case 'TEXT_MESSAGE_END':if(!message||closed||e.messageId!==message)throw Error('Invalid message end');closed=true;break;
      case 'RUN_FINISHED':if(!closed||e.runId!==input.runId||e.threadId!==input.threadId||e.outcome&&e.outcome.type!=='success')throw Error('Invalid terminal');finished=true;break;
      case 'RUN_ERROR':throw Error('Server reported failure');default:throw Error('Unexpected event for this profile');}
   }
   while(true){const {done,value}=await reader.read();if(done)break;bytes+=value.byteLength;if(bytes>65536)throw Error('Response too large');buffer+=decoder.decode(value,{stream:true});let i;while((i=buffer.indexOf('\n\n'))>=0){consume(buffer.slice(0,i));buffer=buffer.slice(i+2);}}
   buffer+=decoder.decode();if(buffer.trim()||!finished)throw Error('Truncated run');status.textContent='Run completed. Public lookup only.';
  }catch(e){status.textContent=controller.signal.aborted?'Reading stopped; run outcome unconfirmed.':'Run unsuccessful or unconfirmed: '+e.message;controller.abort();}finally{clearTimeout(timer);controller=null;run.disabled=false;stop.disabled=true;}
 });
})();
