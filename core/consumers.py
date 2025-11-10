import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import Message
from asgiref.sync import sync_to_async

class MyMesasnger(AsyncWebsocketConsumer):
    async def connect(self):
        print("WebSocket path:", self.scope["path"])
        
        self.room_name = self.scope["url_route"]["kwargs"]["room_name"]
        self.room_group_name = f"chat_{self.room_name}"
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()
        
        
    async def disconnect(self,close_code):
        await self.channel_layer.group_discard(self.room_group_name,self.channel_name)
        print(f"Disconnected from {self.room_group_name}")
        
        
    async def receive(self, text_data):
        data = json.loads(text_data)    
        action = data.get("action")
        
        if action == 'message':
            username = data["username"]
            message = data["message"]
            
            await self.save_message(username,self.room_name,message)  
            
            await self.channel_layer.group_send( 
                self.room_group_name,
            {
                "type":"send_chat",
                "username":username,
                "message":message
            })
        
        elif action == "typing":
            username = data["username"]
            
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    "type":"chat_typing",
                    "username":username
                }
            )
            
            
    async def send_chat(self,event):
        await self.send(text_data=json.dumps({
            "type":"message",
            "username":event["username"],
            "message":event["message"]
            
        }))
        
        
    async def chat_typing(self,event):
        await self.send(text_data=json.dumps({
            "type":"typing",
            "username":event["username"]
        }))
        
    @sync_to_async
    def save_message(self,username,room,message):
        Message.objects.create(username=username,room=room,message=message)
        