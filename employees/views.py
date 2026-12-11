from django.shortcuts import render

# Create your views here.

Employees = [
        {'id': 1, 'name': 'Karthikn A', 'position': 'Software Engineer','salary': 50000},
        {'id': 2, 'name': 'Vasanth', 'position': 'Project Manager','salary': 60000},
        {'id': 3, 'name': 'Murali', 'position': 'Data Analyst','salary': 45000},
        {'id': 4, 'name': 'Layola', 'position': 'UX Designer','salary': 55000},
        {'id': 5, 'name': 'Basith', 'position': 'DevOps Engineer','salary': 65000},
    ]

def index(request):
    
    return render(request, 'index.html')
def home(request):
    
    
    return render(request,'home.html')


def employess(request):
      
      
      
    return render(request,'Emplist.html',{'employ':Employees})

def employeedetails(request,id):
    print(id,type(id))
    emp=None
    for e in Employees:
        if e['id'] == id:
            emp = e
        
       
    return render(request,'Empdetails.html',{'employee':emp})


