from django.shortcuts import redirect, render

# Create your views here.
products_list=[
    {'id':1 , 'name':'pant','cost':100},
    {'id':2 , 'name':'pant1','cost':110},
    {'id':3 , 'name':'pant2','cost':120},
    {'id':4 , 'name':'shirt','cost':200}
]


def home(req):
    return render(req,'home.html',{'products':products_list})

def upload(req):
    if req.method=='POST':
        id=len(products_list)+1
        n=req.POST.get('name1')
        c=req.POST.get('cost1')
        n={
            'id':id,
            'name':n,
            'cost':c
        }
        products_list.append(n)
    return redirect('/')

def dele(req,id):
    prod=[]
    global products_list
    for p in products_list:
        if p.get('id')!=int(id):
            prod.append(p)
    products_list=prod
    return redirect('/')

def edited(req,id):
    if req.method=='POST':
        n1=req.POST.get('nameedit')
        c1=req.POST.get('costedit')
        for i in products_list:
            if i.get('id')==int(id):
                i['name']=n1
                i['cost']=c1
                return redirect('/')


    p=None

    for i in products_list:
        if i.get('id')==int(id):
            p=i
            break
    return render(req,'editpage.html',p)    