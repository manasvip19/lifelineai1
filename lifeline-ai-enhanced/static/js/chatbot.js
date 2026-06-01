document.addEventListener("DOMContentLoaded", () => {

const toggle =
document.getElementById("chat-toggle");

const chatbot =
document.getElementById("chatbot-container");

const closeBtn =
document.getElementById("chat-close");

const sendBtn =
document.getElementById("chat-send");

const input =
document.getElementById("chat-input");

const messages =
document.getElementById("chat-messages");

if(toggle){

toggle.addEventListener("click", () => {

chatbot.style.display = "flex";

toggle.style.display = "none";

});

}

if(closeBtn){

closeBtn.addEventListener("click", () => {

chatbot.style.display = "none";

toggle.style.display = "flex";

});

}

async function sendMessage(){

const msg = input.value.trim();

if(!msg) return;

messages.innerHTML +=
`<div class="user-msg">${msg}</div>`;

input.value="";

try{

const response =
await fetch("/api/copilot",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
message:msg
})

});

const data =
await response.json();

messages.innerHTML +=
`<div class="bot-msg">${data.response}</div>`;

messages.scrollTop =
messages.scrollHeight;

}
catch(error){

messages.innerHTML +=
`<div class="bot-msg">
Server Error
</div>`;

}

}

if(sendBtn){

sendBtn.addEventListener(
"click",
sendMessage
);

}

if(input){

input.addEventListener(
"keypress",
(e)=>{
if(e.key==="Enter"){
sendMessage();
}
}
);

}

});