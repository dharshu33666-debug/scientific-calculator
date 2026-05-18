from tkinter import *
import math
import tkinter.messagebox

root = Tk()
root.title("Standard Calculator")
root.configure(background='white')
root.geometry("480x568+100+100")
root.resizable(False, False)

calc = Frame(root)
calc.grid()


class Calc():

    def __init__(self):
        self.total = 0
        self.current = ""
        self.input_value = True
        self.check_sum = False
        self.op = ""
        self.result = False

    def numberEnter(self, num):

        self.result = False

        firstnum = txtDisplay.get()
        secondnum = str(num)

        if firstnum == "0":
            self.current = secondnum

        else:
            self.current = firstnum + secondnum

        self.display(self.current)

    def display(self, value):

        txtDisplay.delete(0, END)
        txtDisplay.insert(0, value)

    def operation(self, op):

        self.first = float(txtDisplay.get())

        self.op = op
        self.input_value = True

        if op == "add":
            self.display(str(self.first) + "+")

        elif op == "sub":
            self.display(str(self.first) + "-")

        elif op == "multi":
            self.display(str(self.first) + "x")

        elif op == "divide":
            self.display(str(self.first) + "/")

    def sum_of_total(self):

        expression = txtDisplay.get()

        try:
            expression = expression.replace("x", "*")
            result = eval(expression)
            self.display(result)

        except:
            self.display("Error")

    def Clear_Entry(self):

        self.current = "0"
        self.display(0)

    def All_Clear_Entry(self):

        self.current = "0"
        self.total = 0
        self.display(0)

    def Backspace(self):

        self.current = txtDisplay.get()

        if len(self.current) > 1:
            self.current = self.current[:-1]

        else:
            self.current = "0"

        self.display(self.current)

    def mathPM(self):

        self.current = -(float(txtDisplay.get()))
        self.display(self.current)

    # Scientific Functions

    def pi(self):
        self.display(math.pi)

    def tau(self):
        self.display(math.tau)

    def e(self):
        self.display(math.e)

    def squared(self):
        self.display(math.sqrt(float(txtDisplay.get())))

    def cos(self):
        self.display(math.cos(math.radians(float(txtDisplay.get()))))

    def cosh(self):
        self.display(math.cosh(math.radians(float(txtDisplay.get()))))

    def tan(self):
        self.display(math.tan(math.radians(float(txtDisplay.get()))))

    def tanh(self):
        self.display(math.tanh(math.radians(float(txtDisplay.get()))))

    def sin(self):
        self.display(math.sin(math.radians(float(txtDisplay.get()))))

    def sinh(self):
        self.display(math.sinh(math.radians(float(txtDisplay.get()))))

    def log(self):
        self.display(math.log(float(txtDisplay.get())))

    def exp(self):
        self.display(math.exp(float(txtDisplay.get())))

    def acosh(self):
        self.display(math.acosh(float(txtDisplay.get())))

    def asinh(self):
        self.display(math.asinh(float(txtDisplay.get())))

    def expm1(self):
        self.display(math.expm1(float(txtDisplay.get())))

    def lgamma(self):
        self.display(math.lgamma(float(txtDisplay.get())))

    def degrees(self):
        self.display(math.degrees(float(txtDisplay.get())))

    def log2(self):
        self.display(math.log2(float(txtDisplay.get())))

    def log10(self):
        self.display(math.log10(float(txtDisplay.get())))

    def log1p(self):
        self.display(math.log1p(float(txtDisplay.get())))


added_value = Calc()

# Display

txtDisplay = Entry(calc,
                   font=('Helvetica', 20, 'bold'),
                   bg='black',
                   fg='white',
                   bd=30,
                   width=28,
                   justify=RIGHT)

txtDisplay.grid(row=0, column=0, columnspan=4)
txtDisplay.insert(0, "0")

# Number Buttons

numberpad = "789456123"

i = 0

btn = []

for j in range(2, 5):

    for k in range(3):

        btn.append(Button(calc,
                          width=6,
                          height=2,
                          bg='black',
                          fg='white',
                          font=('Helvetica', 20, 'bold'),
                          bd=4,
                          text=numberpad[i]))

        btn[i].grid(row=j, column=k)

        btn[i]["command"] = lambda x=numberpad[i]: added_value.numberEnter(x)

        i += 1

# Main Buttons

Button(calc, text="C", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=added_value.Clear_Entry).grid(row=1, column=0)

Button(calc, text="CE", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=added_value.All_Clear_Entry).grid(row=1, column=1)

Button(calc, text="⌫", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=added_value.Backspace).grid(row=1, column=2)

Button(calc, text="+", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=lambda: added_value.operation("add")).grid(row=1, column=3)

Button(calc, text="-", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=lambda: added_value.operation("sub")).grid(row=2, column=3)

Button(calc, text="x", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=lambda: added_value.operation("multi")).grid(row=3, column=3)

Button(calc, text="/", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=lambda: added_value.operation("divide")).grid(row=4, column=3)

Button(calc, text="0", width=6, height=2,
       bg='black',
       fg='white',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=lambda: added_value.numberEnter(0)).grid(row=5, column=0)

Button(calc, text=".", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=lambda: added_value.numberEnter(".")).grid(row=5, column=1)

Button(calc, text=chr(177), width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=added_value.mathPM).grid(row=5, column=2)

Button(calc, text="=", width=6, height=2,
       bg='powder blue',
       font=('Helvetica', 20, 'bold'),
       bd=4,
       command=added_value.sum_of_total).grid(row=5, column=3)


# Scientific Window

def Scientific():

    sci = Toplevel(root)

    sci.title("Scientific Calculator")

    sci.configure(background='white')

    sci.geometry("700x450+150+100")

    sci.resizable(False, False)

    Label(sci,
          text="Scientific Calculator",
          font=('Helvetica', 28, 'bold'),
          bg='black',
          fg='white').grid(row=0, column=0, columnspan=4)

    Button(sci, text="pi", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.pi).grid(row=1, column=0)

    Button(sci, text="Cos", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.cos).grid(row=1, column=1)

    Button(sci, text="tan", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.tan).grid(row=1, column=2)

    Button(sci, text="sin", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.sin).grid(row=1, column=3)

    Button(sci, text="2pi", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.tau).grid(row=2, column=0)

    Button(sci, text="Cosh", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.cosh).grid(row=2, column=1)

    Button(sci, text="tanh", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.tanh).grid(row=2, column=2)

    Button(sci, text="sinh", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.sinh).grid(row=2, column=3)

    Button(sci, text="log", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.log).grid(row=3, column=0)

    Button(sci, text="exp", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.exp).grid(row=3, column=1)

    Button(sci, text="Mod", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=lambda: added_value.operation("mod")).grid(row=3, column=2)

    Button(sci, text="e", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.e).grid(row=3, column=3)

    Button(sci, text="log10", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.log10).grid(row=4, column=0)

    Button(sci, text="log1p", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.log1p).grid(row=4, column=1)

    Button(sci, text="expm1", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.expm1).grid(row=4, column=2)

    Button(sci, text="gamma", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.lgamma).grid(row=4, column=3)

    Button(sci, text="log2", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.log2).grid(row=5, column=0)

    Button(sci, text="deg", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.degrees).grid(row=5, column=1)

    Button(sci, text="acosh", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.acosh).grid(row=5, column=2)

    Button(sci, text="asinh", width=8, height=2,
           bg='black', fg='white',
           font=('Helvetica', 16, 'bold'),
           command=added_value.asinh).grid(row=5, column=3)


# Exit

def iExit():

    iExit = tkinter.messagebox.askyesno(
        "Calculator",
        "Do you want to exit ?")

    if iExit > 0:
        root.destroy()


# Menu

menubar = Menu(root)

filemenu = Menu(menubar, tearoff=0)

menubar.add_cascade(label='File', menu=filemenu)

filemenu.add_command(label="Scientific Calculator",
                     command=Scientific)

filemenu.add_separator()

filemenu.add_command(label="Exit",
                     command=iExit)

root.config(menu=menubar)

root.mainloop()
