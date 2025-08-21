from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
class Question:
    def __init__(self,que,a,b,c,d):
        self.que = que
        self.a = a
        self.b = b
        self.c = c
        self.d = d
        

def testpaper(request):
    questions = [
            Question("Sachin Tendulkar is known as: ","Master Blaster","God of Cricket","Both a and b","None of the above"),
            Question("virat Kohli is: ","cricketer","gymmanastics","politician","Admin"),
            Question("Sachin Pilot is known as: ","Master Blaster","God of Cricket","Politician","None of the above"),
            Question("Sunil Gavaskar is known as: ","Little Blaster","God of Cricket","Both a and b","None of the above"),
            Question("Virendra Sehwag is known as: ","viru","God of Cricket","Both a and b","None of the above")
    ]



    data = {'questions':questions}
    return render(request,'testpaper.html',data)

def result(request):
    return HttpResponse("Result")


