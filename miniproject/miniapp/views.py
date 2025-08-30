from django.shortcuts import render


# Create your views here.
def home(requset): 
    context={'students':(
       {'name':'kallen bhaiya','degree':'b.tech','branch':'py','age':22,'percentage':81,'mock_rating':'1*'},
       {'name':'guddu pandit','degree':'ba','branch':'py','age':23,'percentage':74,'mock_rating':'1*'},
       {'name':'munna bhaiya','degree':'b.sc','branch':'py','age':24,'percentage':78,'mock_rating':'2'},
       {'name':'bablu pandit','degree':'b.com','branch':'py','age':21,'percentage':90,'mock_rating':'1'},
       {'name':'sachiv ji','degree':'b.tech','branch':'q','age':20,'percentage':89,'mock_rating':'2'},
       {'name':'rinki','degree':'b.tech','branch':'q','age':22,'percentage':70,'mock_rating':'1'},
       {'name':'banraksh','degree':'b.ed','branch':'q','age':20,'percentage':64,'mock_rating':'1*'},
       {'name':'prahald cha','degree':'b.tech','branch':'q','age':21,'percentage':94,'mock_rating':'1'},
       {'name':'vikas','degree':'m.com','branch':'py','q':22,'age':20,'percentage':53,'mock_rating':'2'},
       {'name':'sweetie','degree':'b.com','branch':'py','age':23,'percentage':80,'mock_rating':'2'}, 
       {'name': 'jeetu bhaiya', 'degree': 'b.tech', 'branch': 'py', 'age': 24, 'percentage': 92, 'mock_rating': '*'},
    {'name': 'abhi the topper', 'degree': 'b.sc', 'branch': 'py', 'age': 22, 'percentage': 88, 'mock_rating': '2'},
    {'name': 'sachiv ji', 'degree': 'ba', 'branch': 'py', 'age': 26, 'percentage': 80, 'mock_rating': '*'},
    {'name': 'meena kumar', 'degree': 'b.tech', 'branch': 'py', 'age': 23, 'percentage': 76, 'mock_rating': '1'},
    {'name': 'elnaaz hacker', 'degree': 'bca', 'branch': 'py', 'age': 21, 'percentage': 81, 'mock_rating': '1'},
    {'name': 'sandeep bhaiya', 'degree': 'b.tech', 'branch': 'py', 'age': 25, 'percentage': 79, 'mock_rating': '2'},

    {'name': 'harsh beniwal', 'degree': 'b.com', 'branch': 'py', 'age': 22, 'percentage': 74, 'mock_rating': '1'},
    {'name': 'vipul goel', 'degree': 'bba', 'branch': 'py', 'age': 24, 'percentage': 83, 'mock_rating': '*'},
    {'name': 'tyagi baba', 'degree': 'ba', 'branch': 'py', 'age': 28, 'percentage': 69, 'mock_rating': '2'},
    {'name': 'shivangi mama', 'degree': 'b.sc', 'branch': 'py', 'age': 23, 'percentage': 78, 'mock_rating': '1'},
    {'name': 'manoj agent', 'degree': 'b.tech', 'branch': 'py', 'age': 27, 'percentage': 86, 'mock_rating': '2'},
    {'name': 'prerna aspirant', 'degree': 'bca', 'branch': 'py', 'age': 22, 'percentage': 77, 'mock_rating': '1'},

    {'name': 'anand sir', 'degree': 'b.tech', 'branch': 'py', 'age': 29, 'percentage': 91, 'mock_rating': '*'},
    {'name': 'lucky srivastav', 'degree': 'ba', 'branch': 'py', 'age': 21, 'percentage': 73, 'mock_rating': '1'},
    {'name': 'anu the dreamer', 'degree': 'b.sc', 'branch': 'py', 'age': 20, 'percentage': 70, 'mock_rating': '*'},
    {'name': 'sunaina topper', 'degree': 'b.com', 'branch': 'py', 'age': 23, 'percentage': 89, 'mock_rating': '2'},
    {'name': 'ganesh gaitonde', 'degree': 'bba', 'branch': 'py', 'age': 25, 'percentage': 85, 'mock_rating': '1'},
    {'name': 'hathoda tyagi', 'degree': 'ba', 'branch': 'py', 'age': 27, 'percentage': 66, 'mock_rating': '*'},
    {'name': 'bunny hacker', 'degree': 'b.tech', 'branch': 'py', 'age': 22, 'percentage': 87, 'mock_rating': '2'},
    {'name': 'arpit the silent', 'degree': 'b.com', 'branch': 'py', 'age': 24, 'percentage': 84, 'mock_rating': '*'},
 
       ),
    } 

    return render(requset, 'home.html',context)

def pyspider(request):
    context={'students':(
       {'name':'kallen bhaiya','degree':'b.tech','branch':'py','age':22,'percentage':81,'mock_rating':'1*'},
       {'name':'guddu pandit','degree':'ba','branch':'py','age':23,'percentage':74,'mock_rating':'1*'},
       {'name':'munna bhaiya','degree':'b.sc','branch':'py','age':24,'percentage':78,'mock_rating':'2'},
       {'name':'bablu pandit','degree':'b.com','branch':'py','age':21,'percentage':90,'mock_rating':'1'},
       {'name':'sachiv ji','degree':'b.tech','branch':'q','age':20,'percentage':89,'mock_rating':'2'},
       {'name':'rinki','degree':'b.tech','branch':'q','age':22,'percentage':70,'mock_rating':'1'},
       {'name':'banraksh','degree':'b.ed','branch':'q','age':20,'percentage':64,'mock_rating':'1*'},
       {'name':'prahald cha','degree':'b.tech','branch':'q','age':21,'percentage':94,'mock_rating':'1'},
       {'name':'vikas','degree':'m.com','branch':'py','q':22,'age':20,'percentage':53,'mock_rating':'2'},
       {'name':'sweetie','degree':'b.com','branch':'py','age':23,'percentage':80,'mock_rating':'2'},
       {'name': 'jeetu bhaiya', 'degree': 'b.tech', 'branch': 'py', 'age': 24, 'percentage': 92, 'mock_rating': '*'},
    {'name': 'abhi the topper', 'degree': 'b.sc', 'branch': 'py', 'age': 22, 'percentage': 88, 'mock_rating': '2'},
    {'name': 'sachiv ji', 'degree': 'ba', 'branch': 'py', 'age': 26, 'percentage': 80, 'mock_rating': '*'},
    {'name': 'meena kumar', 'degree': 'b.tech', 'branch': 'py', 'age': 23, 'percentage': 76, 'mock_rating': '1'},
    {'name': 'elnaaz hacker', 'degree': 'bca', 'branch': 'py', 'age': 21, 'percentage': 81, 'mock_rating': '1'},
    {'name': 'sandeep bhaiya', 'degree': 'b.tech', 'branch': 'py', 'age': 25, 'percentage': 79, 'mock_rating': '2'},

    {'name': 'harsh beniwal', 'degree': 'b.com', 'branch': 'py', 'age': 22, 'percentage': 74, 'mock_rating': '1'},
    {'name': 'vipul goel', 'degree': 'bba', 'branch': 'py', 'age': 24, 'percentage': 83, 'mock_rating': '*'},
    {'name': 'tyagi baba', 'degree': 'ba', 'branch': 'py', 'age': 28, 'percentage': 69, 'mock_rating': '2'},
    {'name': 'shivangi mama', 'degree': 'b.sc', 'branch': 'py', 'age': 23, 'percentage': 78, 'mock_rating': '1'},
    {'name': 'manoj agent', 'degree': 'b.tech', 'branch': 'py', 'age': 27, 'percentage': 86, 'mock_rating': '2'},
    {'name': 'prerna aspirant', 'degree': 'bca', 'branch': 'py', 'age': 22, 'percentage': 77, 'mock_rating': '1'},

    {'name': 'anand sir', 'degree': 'b.tech', 'branch': 'py', 'age': 29, 'percentage': 91, 'mock_rating': '*'},
    {'name': 'lucky srivastav', 'degree': 'ba', 'branch': 'py', 'age': 21, 'percentage': 73, 'mock_rating': '1'},
    {'name': 'anu the dreamer', 'degree': 'b.sc', 'branch': 'py', 'age': 20, 'percentage': 70, 'mock_rating': '*'},
    {'name': 'sunaina topper', 'degree': 'b.com', 'branch': 'py', 'age': 23, 'percentage': 89, 'mock_rating': '2'},
    {'name': 'ganesh gaitonde', 'degree': 'bba', 'branch': 'py', 'age': 25, 'percentage': 85, 'mock_rating': '1'},
    {'name': 'hathoda tyagi', 'degree': 'ba', 'branch': 'py', 'age': 27, 'percentage': 66, 'mock_rating': '*'},
    {'name': 'bunny hacker', 'degree': 'b.tech', 'branch': 'py', 'age': 22, 'percentage': 87, 'mock_rating': '2'},
    {'name': 'arpit the silent', 'degree': 'b.com', 'branch': 'py', 'age': 24, 'percentage': 84, 'mock_rating': '*'},
  
       ),
    } 

    return render(request, 'pyspider.html',context)

def qspider(request):
     context={'students':(
       {'name':'kallen bhaiya','degree':'b.tech','branch':'py','age':22,'percentage':81,'mock_rating':'*'},
       {'name':'guddu pandit','degree':'ba','branch':'py','age':23,'percentage':74,'mock_rating':'*'},
       {'name':'munna bhaiya','degree':'b.sc','branch':'py','age':24,'percentage':78,'mock_rating':'2'},
       {'name':'bablu pandit','degree':'b.com','branch':'py','age':21,'percentage':90,'mock_rating':'1'},
       {'name':'sachiv ji','degree':'b.tech','branch':'q','age':20,'percentage':89,'mock_rating':'2'},
       {'name':'rinki','degree':'b.tech','branch':'q','age':22,'percentage':70,'mock_rating':'1'},
       {'name':'banraksh','degree':'b.ed','branch':'q','age':20,'percentage':64,'mock_rating':'*'},
       {'name':'prahald cha','degree':'b.tech','branch':'q','age':21,'percentage':94,'mock_rating':'1'},
       {'name':'vikas','degree':'m.com','branch':'py','q':22,'age':20,'percentage':53,'mock_rating':'2'},
       {'name':'sweetie','degree':'b.com','branch':'py','age':23,'percentage':80,'mock_rating':'2'},
       {'name': 'jeetu bhaiya', 'degree': 'b.tech', 'branch': 'py', 'age': 24, 'percentage': 92, 'mock_rating': '*'},
    {'name': 'abhi the topper', 'degree': 'b.sc', 'branch': 'q', 'age': 22, 'percentage': 88, 'mock_rating': '2'},
    {'name': 'sachiv ji', 'degree': 'ba', 'branch': 'py', 'age': 26, 'percentage': 80, 'mock_rating': '*'},
    {'name': 'meena kumar', 'degree': 'b.tech', 'branch': 'q', 'age': 23, 'percentage': 76, 'mock_rating': '1'},
    {'name': 'elnaaz hacker', 'degree': 'bca', 'branch': 'q', 'age': 21, 'percentage': 81, 'mock_rating': '1'},
    {'name': 'sandeep bhaiya', 'degree': 'b.tech', 'branch': 'q', 'age': 25, 'percentage': 79, 'mock_rating': '2'},

    {'name': 'harsh beniwal', 'degree': 'b.com', 'branch': 'q', 'age': 22, 'percentage': 74, 'mock_rating': '1'},
    {'name': 'vipul goel', 'degree': 'bba', 'branch': 'py', 'age': 24, 'percentage': 83, 'mock_rating': '*'},
    {'name': 'tyagi baba', 'degree': 'ba', 'branch': 'q', 'age': 28, 'percentage': 69, 'mock_rating': '2'},
    {'name': 'shivangi mama', 'degree': 'b.sc', 'branch': 'py', 'age': 23, 'percentage': 78, 'mock_rating': '1'},
    {'name': 'manoj agent', 'degree': 'b.tech', 'branch': 'q', 'age': 27, 'percentage': 86, 'mock_rating': '*'},    
    {'name': 'prerna aspirant', 'degree': 'bca', 'branch': 'py', 'age': 22, 'percentage': 77, 'mock_rating': '1'},

    {'name': 'anand sir', 'degree': 'b.tech', 'branch': 'py', 'age': 29, 'percentage': 91, 'mock_rating': '*'},
    {'name': 'lucky srivastav', 'degree': 'ba', 'branch': 'q', 'age': 21, 'percentage': 73, 'mock_rating': '1'},
    {'name': 'anu the dreamer', 'degree': 'b.sc', 'branch': 'py', 'age': 20, 'percentage': 70, 'mock_rating': '*'},
    {'name': 'sunaina topper', 'degree': 'b.com', 'branch': 'q', 'age': 23, 'percentage': 89, 'mock_rating': '2'},
    {'name': 'ganesh gaitonde', 'degree': 'bba', 'branch': 'py', 'age': 25, 'percentage': 85, 'mock_rating': '1'},
    {'name': 'hathoda tyagi', 'degree': 'ba', 'branch': 'py', 'age': 27, 'percentage': 66, 'mock_rating': '*'},
    {'name': 'bunny hacker', 'degree': 'b.tech', 'branch': 'py', 'age': 22, 'percentage': 87, 'mock_rating': '2'},
    {'name': 'arpit the silent', 'degree': 'b.com', 'branch': 'q', 'age': 24, 'percentage': 84, 'mock_rating': '*'},
  
       ),
    } 
     return render(request,'qspider.html',context)

def pystar(request):
     context={'students':(
       {'name':'kallen bhaiya','degree':'b.tech','branch':'py','age':22,'percentage':81,'mock_rating':'*'},
       {'name':'guddu pandit','degree':'ba','branch':'py','age':23,'percentage':74,'mock_rating':'*'},
       {'name':'munna bhaiya','degree':'b.sc','branch':'py','age':24,'percentage':78,'mock_rating':'2'},
       {'name':'bablu pandit','degree':'b.com','branch':'py','age':21,'percentage':90,'mock_rating':'1'},
       {'name':'sachiv ji','degree':'b.tech','branch':'q','age':20,'percentage':89,'mock_rating':'2'},
       {'name':'rinki','degree':'b.tech','branch':'q','age':22,'percentage':70,'mock_rating':'1'},
       {'name':'banraksh','degree':'b.ed','branch':'q','age':20,'percentage':64,'mock_rating':'*'},
       {'name':'prahald cha','degree':'b.tech','branch':'q','age':21,'percentage':94,'mock_rating':'1'},
       {'name':'vikas','degree':'m.com','branch':'py','q':22,'age':20,'percentage':53,'mock_rating':'2'},
       {'name':'sweetie','degree':'b.com','branch':'py','age':23,'percentage':80,'mock_rating':'2'},
       {'name': 'jeetu bhaiya', 'degree': 'b.tech', 'branch': 'py', 'age': 24, 'percentage': 92, 'mock_rating': '*'},
    {'name': 'abhi the topper', 'degree': 'b.sc', 'branch': 'q', 'age': 22, 'percentage': 88, 'mock_rating': '2'},
    {'name': 'sachiv ji', 'degree': 'ba', 'branch': 'py', 'age': 26, 'percentage': 80, 'mock_rating': '*'},
    {'name': 'meena kumar', 'degree': 'b.tech', 'branch': 'q', 'age': 23, 'percentage': 76, 'mock_rating': '1'},
    {'name': 'elnaaz hacker', 'degree': 'bca', 'branch': 'q', 'age': 21, 'percentage': 81, 'mock_rating': '1'},
    {'name': 'sandeep bhaiya', 'degree': 'b.tech', 'branch': 'q', 'age': 25, 'percentage': 79, 'mock_rating': '2'},

    {'name': 'harsh beniwal', 'degree': 'b.com', 'branch': 'q', 'age': 22, 'percentage': 74, 'mock_rating': '1'},
    {'name': 'vipul goel', 'degree': 'bba', 'branch': 'py', 'age': 24, 'percentage': 83, 'mock_rating': '*'},
    {'name': 'tyagi baba', 'degree': 'ba', 'branch': 'q', 'age': 28, 'percentage': 69, 'mock_rating': '2'},
    {'name': 'shivangi mama', 'degree': 'b.sc', 'branch': 'py', 'age': 23, 'percentage': 78, 'mock_rating': '1'},
    {'name': 'manoj agent', 'degree': 'b.tech', 'branch': 'q', 'age': 27, 'percentage': 86, 'mock_rating': '*'},    
    {'name': 'prerna aspirant', 'degree': 'bca', 'branch': 'py', 'age': 22, 'percentage': 77, 'mock_rating': '1'},

    {'name': 'anand sir', 'degree': 'b.tech', 'branch': 'py', 'age': 29, 'percentage': 91, 'mock_rating': '*'},
    {'name': 'lucky srivastav', 'degree': 'ba', 'branch': 'q', 'age': 21, 'percentage': 73, 'mock_rating': '1'},
    {'name': 'anu the dreamer', 'degree': 'b.sc', 'branch': 'py', 'age': 20, 'percentage': 70, 'mock_rating': '*'},
    {'name': 'sunaina topper', 'degree': 'b.com', 'branch': 'q', 'age': 23, 'percentage': 89, 'mock_rating': '2'},
    {'name': 'ganesh gaitonde', 'degree': 'bba', 'branch': 'py', 'age': 25, 'percentage': 85, 'mock_rating': '1'},
    {'name': 'hathoda tyagi', 'degree': 'ba', 'branch': 'py', 'age': 27, 'percentage': 66, 'mock_rating': '*'},
    {'name': 'bunny hacker', 'degree': 'b.tech', 'branch': 'py', 'age': 22, 'percentage': 87, 'mock_rating': '2'},
    {'name': 'arpit the silent', 'degree': 'b.com', 'branch': 'q', 'age': 24, 'percentage': 84, 'mock_rating': '*'},
  
       ),
    } 
     return render(request,'pystar.html',context)
def qstar(request):
     context={'students':(
       {'name':'kallen bhaiya','degree':'b.tech','branch':'py','age':22,'percentage':81,'mock_rating':'*'},
       {'name':'guddu pandit','degree':'ba','branch':'py','age':23,'percentage':74,'mock_rating':'*'},
       {'name':'munna bhaiya','degree':'b.sc','branch':'py','age':24,'percentage':78,'mock_rating':'2'},
       {'name':'bablu pandit','degree':'b.com','branch':'py','age':21,'percentage':90,'mock_rating':'1'},
       {'name':'sachiv ji','degree':'b.tech','branch':'q','age':20,'percentage':89,'mock_rating':'2'},
       {'name':'rinki','degree':'b.tech','branch':'q','age':22,'percentage':70,'mock_rating':'1'},
       {'name':'banraksh','degree':'b.ed','branch':'q','age':20,'percentage':64,'mock_rating':'*'},
       {'name':'prahald cha','degree':'b.tech','branch':'q','age':21,'percentage':94,'mock_rating':'1'},
       {'name':'vikas','degree':'m.com','branch':'py','q':22,'age':20,'percentage':53,'mock_rating':'2'},
       {'name':'sweetie','degree':'b.com','branch':'py','age':23,'percentage':80,'mock_rating':'2'},
       {'name': 'jeetu bhaiya', 'degree': 'b.tech', 'branch': 'py', 'age': 24, 'percentage': 92, 'mock_rating': '*'},
    {'name': 'abhi the topper', 'degree': 'b.sc', 'branch': 'q', 'age': 22, 'percentage': 88, 'mock_rating': '2'},
    {'name': 'sachiv ji', 'degree': 'ba', 'branch': 'py', 'age': 26, 'percentage': 80, 'mock_rating': '*'},
    {'name': 'meena kumar', 'degree': 'b.tech', 'branch': 'q', 'age': 23, 'percentage': 76, 'mock_rating': '1'},
    {'name': 'elnaaz hacker', 'degree': 'bca', 'branch': 'q', 'age': 21, 'percentage': 81, 'mock_rating': '1'},
    {'name': 'sandeep bhaiya', 'degree': 'b.tech', 'branch': 'q', 'age': 25, 'percentage': 79, 'mock_rating': '2'},

    {'name': 'harsh beniwal', 'degree': 'b.com', 'branch': 'q', 'age': 22, 'percentage': 74, 'mock_rating': '1'},
    {'name': 'vipul goel', 'degree': 'bba', 'branch': 'py', 'age': 24, 'percentage': 83, 'mock_rating': '*'},
    {'name': 'tyagi baba', 'degree': 'ba', 'branch': 'q', 'age': 28, 'percentage': 69, 'mock_rating': '2'},
    {'name': 'shivangi mama', 'degree': 'b.sc', 'branch': 'py', 'age': 23, 'percentage': 78, 'mock_rating': '1'},
    {'name': 'manoj agent', 'degree': 'b.tech', 'branch': 'q', 'age': 27, 'percentage': 86, 'mock_rating': '*'},    
    {'name': 'prerna aspirant', 'degree': 'bca', 'branch': 'py', 'age': 22, 'percentage': 77, 'mock_rating': '1'},

    {'name': 'anand sir', 'degree': 'b.tech', 'branch': 'py', 'age': 29, 'percentage': 91, 'mock_rating': '*'},
    {'name': 'lucky srivastav', 'degree': 'ba', 'branch': 'q', 'age': 21, 'percentage': 73, 'mock_rating': '1'},
    {'name': 'anu the dreamer', 'degree': 'b.sc', 'branch': 'py', 'age': 20, 'percentage': 70, 'mock_rating': '*'},
    {'name': 'sunaina topper', 'degree': 'b.com', 'branch': 'q', 'age': 23, 'percentage': 89, 'mock_rating': '2'},
    {'name': 'ganesh gaitonde', 'degree': 'bba', 'branch': 'py', 'age': 25, 'percentage': 85, 'mock_rating': '1'},
    {'name': 'hathoda tyagi', 'degree': 'ba', 'branch': 'py', 'age': 27, 'percentage': 66, 'mock_rating': '*'},
    {'name': 'bunny hacker', 'degree': 'b.tech', 'branch': 'py', 'age': 22, 'percentage': 87, 'mock_rating': '2'},
    {'name': 'arpit the silent', 'degree': 'b.com', 'branch': 'q', 'age': 24, 'percentage': 84, 'mock_rating': '*'},
  
       ),
    } 
     return render(request,'qstar.html',context)
