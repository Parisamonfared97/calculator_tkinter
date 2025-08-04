from tkinter import *
from tkinter import ttk, messagebox

#برنامه نویسی رویداد ها event

def my_function(event_info):
    print("ok", event_info)

def enter_function(event_info):
    event_info.widget.config(bg="orange")

def exit_function(event_info):
    event_info.widget.config(bg="light gray")

window = Tk()
window.title("Calculator")
window.geometry("245x310")
window.resizable(FALSE, FALSE)
window.configure(bg="#E6F0FF")

#Entry
Entry(window,bg="#B3D9FF").place(x=20, y=20,width=200,height=72)


#  1
my_1_button = Button(window, width=4, bg="#CCEAFF",text="1")
my_1_button.place(x=20, y=190,height=40)
my_1_button.bind("<Enter>", enter_function)
my_1_button.bind("<Leave>", exit_function)

#  2
my_2_button = Button(window, width=4, bg="#CCEAFF",text="2")
my_2_button.place(x=60, y=190,height=40)
my_2_button.bind("<Enter>", enter_function)
my_2_button.bind("<Leave>", exit_function)

#  3
my_3_button = Button(window, width=4, bg="#CCEAFF",text="3")
my_3_button.place(x=100, y=190,height=40)
my_3_button.bind("<Enter>", enter_function)
my_3_button.bind("<Leave>", exit_function)


#  4
my_4_button = Button(window, width=4,bg="#CCEAFF",text="4")
my_4_button.place(x=20, y=145,height=40)
my_4_button.bind("<Enter>", enter_function)
my_4_button.bind("<Leave>", exit_function)

#  5
my_5_button = Button(window, width=4, bg="#CCEAFF",text="5")
my_5_button.place(x=60, y=145,height=40)
my_5_button.bind("<Enter>", enter_function)
my_5_button.bind("<Leave>", exit_function)

#  6
my_6_button = Button(window, width=4,bg="#CCEAFF",text="6")
my_6_button.place(x=100, y=145,height=40)
my_6_button.bind("<Enter>", enter_function)
my_6_button.bind("<Leave>", exit_function)

#  7
my_7_button = Button(window, width=4, bg="#CCEAFF",text="7")
my_7_button.place(x=20, y=100, height=40)
my_7_button.bind("<Enter>", enter_function)
my_7_button.bind("<Leave>", exit_function)

#  8
my_8_button = Button(window, width=4,bg="#CCEAFF",text="8")
my_8_button.place(x=60, y=100,height=40)
my_8_button.bind("<Enter>", enter_function)
my_8_button.bind("<Leave>", exit_function)

#  9
my_9_button = Button(window, width=4,bg="#CCEAFF",text="9")
my_9_button.place(x=100, y=100,height=40)
my_9_button.bind("<Enter>", enter_function)
my_9_button.bind("<Leave>", exit_function)

#  0
my_0_button = Button(window,  bg="#CCEAFF",text="0")
my_0_button.place(x=20, y=235,width=77,height=40)
my_0_button.bind("<Enter>", enter_function)
my_0_button.bind("<Leave>", exit_function)

#  .
my_point_button = Button(window, width=4, bg="#CCEAFF",text=".")
my_point_button.place(x=100, y=235,height=40)
my_point_button.bind("<Enter>", enter_function)
my_point_button.bind("<Leave>", exit_function)

#  /
my_division_button = Button(window, width=4, bg="#CCEAFF",text="/")
my_division_button.place(x=140, y=100,height=40)
my_division_button.bind("<Enter>", enter_function)
my_division_button.bind("<Leave>", exit_function)

#  *
my_times_button = Button(window, width=4, bg="#CCEAFF",text="*")
my_times_button.place(x=140, y=145,height=40)
my_times_button.bind("<Enter>", enter_function)
my_times_button.bind("<Leave>", exit_function)

#  -
my_minus_button = Button(window, width=4,bg="#CCEAFF",text="-")
my_minus_button.place(x=140, y=190,height=40)
my_minus_button.bind("<Enter>", enter_function)
my_minus_button.bind("<Leave>", exit_function)

#  +
my_plus_button = Button(window, width=4, bg="#CCEAFF",text="+")
my_plus_button.place(x=140, y=235,height=40)
my_plus_button.bind("<Enter>", enter_function)
my_plus_button.bind("<Leave>", exit_function)

#  %
my_percent_button = Button(window, width=4,bg="#CCEAFF",text="%")
my_percent_button.place(x=180, y=100,height=40)
my_percent_button.bind("<Enter>", enter_function)
my_percent_button.bind("<Leave>", exit_function)

#  1/x
my_x_button = Button(window, width=4,bg="#CCEAFF",text="1/x")
my_x_button.place(x=180, y=145,height=40)
my_x_button.bind("<Enter>", enter_function)
my_x_button.bind("<Leave>", exit_function)

# =
my_equal_button = Button(window, width=4, bg="#CCEAFF",text="=")
my_equal_button.place(x=180, y=190,height=85)
my_equal_button.bind("<Enter>", enter_function)
my_equal_button.bind("<Leave>", exit_function)




window.mainloop()