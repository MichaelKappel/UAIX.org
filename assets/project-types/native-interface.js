(function(){
"use strict";
const catalog=window.UAIXProjectTypes, api=window.UAIXProjectProfile;
const fields=new WeakMap();
const valid=new Set(catalog.types.map(t=>t.id));
function field(tag,txt){const e=document.createElement(tag);if(txt)e.textContent=txt;return e;}
function orderedAdditional(el){const selected=Array.from(el.selectedOptions,e=>e.value);return [...new Set([...(el.dataset.pickerOrder||"").split(",").filter(id=>selected.includes(id)),...selected])];}
function selection(root){const f=fields.get(root);if(!f)return null;if(f.gated&&!valid.has(f.primary.value))return null;const p=api.resolve(catalog,f.primary.value,f.additional ? orderedAdditional(f.additional) : [],f.scope.value,f.custom.value);if(p&&f.book&&p.project_types.some(x=>["book","publishing","fiction","translation"].includes(x)))p.book_workspace=f.book.profile();return p;}
function writeUrl(url,root){const f=fields.get(root);if(!f)return url;const p=selection(root);if(!p){url.searchParams.delete("project");url.searchParams.delete("code");return url;}url.searchParams.set("project",p.project_types.join(","));url.searchParams.set("code",p.declared_code_scope);return url;}
function mount(root,host,wizard){if(!root||!host||fields.has(root))return;const box=root.querySelector("[data-uaix-project-selector]");if(!box)return;
const primary=box.querySelector("[data-project-primary]"),additional=box.querySelector("[data-project-additional]"),scope=box.querySelector("[data-project-code]"),custom=box.querySelector("[data-project-custom]"),status=box.querySelector("[data-project-status]"),warning=box.querySelector("[data-project-init-warning]");
if(!primary||(!additional&&!box.hasAttribute("data-simple-project-selector"))||!scope||!custom||!status||!warning)return;
const f={primary,additional,scope,custom,gated:!!root.querySelector("[data-project-gated-controls]")};fields.set(root,f);if(!box.hasAttribute("data-simple-project-selector")&&window.UAIXBookUI&&box.querySelector("[data-project-book-host]")){f.book=window.UAIXBookUI.mount(box.querySelector("[data-project-book-host]"),{codeScope:()=>scope.value});}
const incoming=root.dataset.publicSelection?JSON.parse(root.dataset.publicSelection):null;const q=incoming&&incoming.operation!=="create"?new URLSearchParams():new URL(incoming?(incoming.url||incoming.candidateUrl):location.href).searchParams,ids=(q.get("project")||"").split(",").filter(Boolean);primary.value=valid.has(ids[0])?ids[0]:(box.hasAttribute("data-simple-project-selector")?"__discover__":"");if(additional){for(const opt of additional.options)opt.selected=ids.slice(1).includes(opt.value);additional.dataset.pickerOrder=ids.slice(1).join(",");}scope.value=["auto","yes","no"].includes(q.get("code"))?q.get("code"):"auto";
function refresh(){const p=selection(root);if(f.book){f.book.box.hidden=!(p&&p.book_workspace);f.book.refresh();}if(box.hasAttribute("data-simple-project-selector")){
const ids=p?p.project_types:[];if(f.gated)box.querySelector("[data-simple-project-more]").hidden=!valid.has(primary.value);box.querySelector("[data-simple-custom]").hidden=!ids.includes("custom");status.textContent="";
}else status.textContent=p?api.guidance(Object.assign({},p,{book_workspace:undefined})):"No project type selected. Inspect actual work before assuming code.";}
if(box.hasAttribute("data-simple-project-selector")&&(scope.value!=="auto"||ids.length>1))box.querySelector("[data-simple-project-more]").open=true;
if(window.UAIXCatalogPicker){const picker=window.UAIXCatalogPicker;picker.mount(primary,{key:"create-primary",groups:()=>picker.projectGroups(primary)});if(additional)picker.mount(additional,{key:"create-additional",multiple:true,ordered:true,groups:()=>picker.projectGroups(additional).map(g=>({...g,items:g.items.filter(i=>i.id!==primary.value)}))});}
refresh();box.addEventListener("change",()=>{if(additional){for(const opt of additional.options)if(opt.value===primary.value)opt.selected=false;}refresh();if(window.UAIXCatalogPicker)window.UAIXCatalogPicker.refresh(box);if(wizard){const u=writeUrl(new URL(location.href),root);history.replaceState(null,"",u.toString());root.dispatchEvent(new Event("uaix-project-profile-change"));}});
box.dataset.projectControlsState="bound";
}
function ready(root){const box=root.querySelector("[data-uaix-project-selector]");if(!box||!fields.has(root))return;box.dataset.projectControlsState="ready";box.querySelector("[data-project-init-warning]").hidden=true;}
function guidance(root){return api.guidance(selection(root));}
function planningPrompt(root,text){const p=selection(root);if(!p)return "Inspect the actual project, not necessarily a software repository. Existing canonical package rules remain applicable.\n\n"+api.guidance(null)+"\n\n"+text;return api.guidance(p)+"\nThe project-specific guidance above governs discovery and verification. The existing canonical starter may still contain software-oriented records: do not invent code, tools or tests; document inapplicability where permitted. Keep required files and protected anchors intact.\n\n"+text;}
window.UAIXNativeProject={mount,ready,selection,writeUrl,guidance,planningPrompt};
})();
