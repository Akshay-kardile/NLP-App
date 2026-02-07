from tkinter import *
from mydb import Database
from tkinter import messagebox
from nlp_API import API


class NLPApp:
    def __init__(self):
        #create db object
        self.dbo=Database()
        self.apio=API()
        #login GUI load on screen 
        self.root=Tk()             
        self.root.title("NLPApp")    
        self.root.geometry("300x600")   
        self.root.configure(bg="#424870")
        self.root.iconbitmap('resourses/favicon.ico')

        self.login_GUI()

        self.root.mainloop()    


    def login_GUI(self):
        self.clear()

        heading=Label(self.root, text="NLP APP",bg="#424870",fg="white")
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana',24,'bold'))

        label1=Label(self.root, text='Enter Email')
        label1.pack(pady=(5,5))

        self.input_email=Entry(self.root,width=40)
        self.input_email.pack(pady=(10,10),ipady=4)

        label2=Label(self.root,text="Enter Password")
        label2.pack()

        self.input_pass=Entry(self.root,width=40,show='*')
        self.input_pass.pack(pady=(10,10),ipady=4)

        login_btn=Button(self.root,text="Login",width=30,height=2,command=self.perform_login)
        login_btn.pack(pady=(10,10))

        label2=Label(self.root,text="not a member?", fg='black')
        label2.pack(pady=(20,10))

        register_btn=Button(self.root,text="Register",width=30,height=2, command=self.register_gui)
        register_btn.pack(pady=(10,10))

    def register_gui(self):
        self.clear()

        heading2=Label(self.root, text='NLPApp',bg="#424870", fg='white')
        heading2.pack(pady=(30,30))
        heading2.configure(font=('verdana',24,'bold'))

        label1=Label(self.root, text="Enter Your Name")
        label1.pack(pady=(5,10))

        self.name_input=Entry(self.root,width=40)
        self.name_input.pack(pady=(5,10),ipady=4)

        label2=Label(self.root,text="Enter Email")
        label2.pack(pady=(5,10))

        self.email_input=Entry(self.root,width=40)
        self.email_input.pack(pady=(5,10),ipady=4)


        label3=Label(self.root,text='Create a Password')
        label3.pack(pady=(5,10))

        self.password_input=Entry(self.root, width=40,show='*')
        self.password_input.pack(pady=(5,10),ipady=4)

        register_btn=Button(self.root,text="Register",width=10,height=2,command=self.perform_registration)
        register_btn.pack(pady=(10,10))

        label4=Label(self.root,text='Have Already Register',fg='black')
        label4.pack(pady=(5,10))

        login_btn=Button(self.root,text='Login',width=10,height=2,command=self.login_GUI)
        login_btn.pack(pady=(5,10))

    def perform_registration(self):

        #fetch the data from the GUI
        name=self.name_input.get()
        email=self.email_input.get()
        password=self.password_input.get()

        response=self.dbo.add_data(name,email,password)
        
        if response:
            messagebox.showinfo('Success','Registration successful.you can login now')

        else:
            messagebox.showerror('error','Email already exists')

    def perform_login(self):
        email=self.input_email.get()
        password=self.input_pass.get()

        response=self.dbo.search(email,password)

        if response:
            messagebox.showinfo('Success','login successful.')
            self.home_gui()

        else:
            messagebox.showerror('error','incorrect email/password')

    def home_gui(self):

        self.clear()

        heading=Label(self.root ,text="NLP APP", bg="#424870", fg="white")
        heading.pack(pady=(30,30))
        heading.configure(font=("verdana",24,"bold"))

        sentiment_btn=Button(self.root, text="Sentiment Analysis", width=30, height=4, command=self.perform_sentiment_analysis)
        sentiment_btn.pack(pady=(20,20))

        ner_btn=Button(self.root, text="Named Entity Recongination", width=30, height=4, command=self.perform_ner)
        ner_btn.pack(pady=(20,20))

        emotion_btn=Button(self.root, text="Emotion Predication", width=30, height=4, command=self.perform_emotion_predication)
        emotion_btn.pack(pady=(20,20))

        logout_btn=Button(self.root, text="Logout", width=20, height=2, bg="red", fg='white', command=self.login_GUI)
        logout_btn.pack(pady=(30,30))


    def perform_sentiment_analysis(self):
        
        self.clear()

        heading=Label(self.root ,text="NLP APP", bg="#424870", fg="white")
        heading.pack(pady=(30,30))
        heading.configure(font=("verdana",24,"bold"))

        heading1=Label(self.root, text='Sentiment Analysis',width=30, bg="#424870", fg="white")
        heading1.pack(pady=(30,30))
        heading1.configure(font=("verdana",18,"bold"))

        label1=Label(self.root,text='Enter Text',fg='black')
        label1.pack(pady=(5,10))

        self.input_sentiment=Entry(self.root,width=40)
        self.input_sentiment.pack(pady=(5,10),ipady=4)

        analyze_btn=Button(self.root,text='Analyze Sentiments',width=20,height=2)
        analyze_btn.pack(pady=(5,10))

        sentiment_result=Label(self.root,text='',bg="#424870",fg='white')
        sentiment_result.pack(pady=(5,10))
        sentiment_result.configure(font=('verdana',16))

        _btn=Button(self.root,text='GO Back',width=20,height=2,bg='red',fg='white', command=self.home_gui)
        _btn.pack(pady=(10,10))

    def do_sentiment_analysis(self):
        text=self.input_sentiment.get()
        result=self.apio.sentiment_analysis(text)

        txt=''
        for i in result['sentiment']:
            txt=txt+ i + '->' + result['sentiment'][i] + '\n'

        print(txt)
        self.sentiment_result['text']=txt


    def perform_ner(self):
        
        self.clear()

        heading=Label(self.root ,text="NLP APP", bg="#424870", fg="white")
        heading.pack(pady=(30,30))
        heading.configure(font=("verdana",24,"bold"))

        heading1=Label(self.root, text='Name Entity Recongination',width=30, bg="#424870", fg="white")
        heading1.pack(pady=(30,30))
        heading1.configure(font=("verdana",18,"bold"))

        label1=Label(self.root,text='Enter Text',fg='black')
        label1.pack(pady=(5,10))

        self.input_name_entity=Entry(self.root,width=40)
        self.input_name_entity.pack(pady=(5,10),ipady=4)

        recongination_btn=Button(self.root,text='Reconginations',width=20,height=2)
        recongination_btn.pack(pady=(5,10))

        ner_result=Label(self.root,text='',bg="#424870",fg='white')
        ner_result.pack(pady=(5,10))
        ner_result.configure(font=('verdana',16))

        _btn=Button(self.root,text='GO Back',width=20,height=2,bg='red',fg='white', command=self.home_gui)
        _btn.pack(pady=(10,10))

    def do_ner(self):
        text=self.input_name_entity.get()
        result=self.apio.ner(text)

        txt=''
        for i in result['name_recognation']:
            txt=txt+ i + '->' + result['name_recognation'][i] + '\n'

        print(txt)
        self.ner_result['text']=txt


    def perform_emotion_predication(self):
        
        self.clear()

        heading=Label(self.root ,text="NLP APP", bg="#424870", fg="white")
        heading.pack(pady=(30,30))
        heading.configure(font=("verdana",24,"bold"))

        heading1=Label(self.root, text='Emotion Predication',width=30, bg="#424870", fg="white")
        heading1.pack(pady=(30,30))
        heading1.configure(font=("verdana",18,"bold"))

        label1=Label(self.root,text='Enter Text',fg='black')
        label1.pack(pady=(5,10))

        self.input_emotion=Entry(self.root,width=40)
        self.input_emotion.pack(pady=(5,10),ipady=4)

        predication_btn=Button(self.root,text='Emotion Predication',width=20,height=2)
        predication_btn.pack(pady=(5,10))

        predication_result=Label(self.root,text='',bg="#424870",fg='white')
        predication_result.pack(pady=(5,10))
        predication_result.configure(font=('verdana',16))

        _btn=Button(self.root,text='GO Back',width=20,height=2,bg='red',fg='white', command=self.home_gui)
        _btn.pack(pady=(10,10))

    def do_emotion_predication(self):
        text=self.input_emotion.get()
        result=self.apio.emotion_prediction(text)

        txt=''
        for i in result['emotions']:
            txt=txt+ i + '->' + result['emotions'][i] + '\n'

        print(txt)
        self.sentiment_result['text']=txt
        


    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()


nlp=NLPApp()

