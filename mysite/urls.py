from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from django.shortcuts import render

# หน้าดักจับข้อมูล HTTP Headers ส่งอาจารย์วิชิต
def info(request):
    ip_address = request.META.get("REMOTE_ADDR", "Unknown")
    res = f'<h1>Your IP Address is : {ip_address}</h1>'
    res += f'<h2>Developer: Panwawisit Bunlopditkorn (67114540314)</h2><hr>'
    
    for k, v in request.headers.items():
        res += f'<p><b>{k}</b>: {v}</p>'
    return HttpResponse(res)

# ฟังก์ชันดึงหน้าแรก Aura Air ที่มึงสร้างไว้ใน templates
def home(request):
    return render(request, 'index.html')

urlpatterns = [
    path('', home),           
    path('index/', home),     
    path('info/', info),      
    path("admin/", admin.site.urls),
]