from tkinter import HIDDEN, NORMAL, Tk, Canvas
root = Tk()
c = Canvas(root, width=400, height=500)
c.configure(bg='white', highlightthickness=0)

bg1 = c.create_rectangle(0,280,400,0, fill='light sky blue',outline='snow')
bg2 = c.create_rectangle(0,240,400,300, fill='steel blue',outline='steel blue')
gg= c.create_polygon(100,200,60,140,160,140,230,210,fill='snow',outline='snow')
f4= c.create_polygon(200,240,240,180,320,190,380,240,fill='SkyBlue2',outline='SkyBlue2')
h= c.create_polygon(300,255,320,225,380,205,400,205,400,255,fill='snow',outline='snow')
h2= c.create_polygon(300,255,320,225,340,230,350,255,fill='cornflower blue',outline='cornflower blue')
h3= c.create_polygon(350,255,340,230,360,230,400,225,400,255,fill='lavender',outline='lavender')
f= c.create_polygon(0,240,20,180,60,140,160,140,230,210,250,220,280,240,fill='lavender',outline='lavender')
f2= c.create_polygon(0,240,20,180,60,140,100,200,180,240,fill='cornflower blue',outline='cornflower blue')
f3= c.create_polygon(100,200,60,140,160,140,230,210,fill='snow',outline='snow')
#------------------------------------------------------------------------------------------
head = c.create_oval(320, 20, 80, 260,  fill='black')
body = c.create_rectangle(80,340,320,140, fill='black')
face = c.create_oval(190, 80, 98.5, 240,  fill='snow',outline='snow')
face = c.create_oval(210, 80, 301, 240,  fill='snow',outline='snow')
#---------------------------------------------------------------------------
footl=c.create_oval(80, 420, 160, 460,  fill='orange',outline='orange')
footr=c.create_oval(240, 420, 320, 460,  fill='orange',outline='orange')
l_leg = c.create_oval(80, 435, 200, 280,  fill='black')
r_leg = c.create_oval(200, 435, 320, 280,  fill='black')
#-------------------------------------------------------------
redface = c.create_oval(80, 380, 320, 300,  fill='black')
redface = c.create_oval(100, 370, 300, 300,  fill='snow',outline='snow')
body2 = c.create_rectangle(100,335,300,160, fill='snow',outline='snow')
#---------------------------------------------------------------------------
#angry_L_eye =c.create_oval(140, 120, 170, 150, outline='black', fill='white',width=5)
angry_LL_eye =c.create_arc(140,120,170,150,extent =-180,outline ='black',fill ='white', width =5)#Angry
angry_RR_eye =c.create_arc(230,120,260,150,extent =-180,outline ='black',fill ='white', width =5)#Angry
#angry_R_eye =c.create_oval(230, 120, 260, 150, outline='black', fill='white',width=5)
#angry_L_e = c.create_line(140, 100,170,120,  width=2,)
#--------------------------------------------------------------------------------------
sad_L_eye= c.create_line(140, 140,155,150, 170, 140, width=5,smooth=1)#sad
sad_R_eye= c.create_line(230, 140,245,150, 260, 140, width=5,smooth=1)#sad
tear = c.create_oval(240, 155, 255, 170,  fill='cornflower blue',outline='cornflower blue')#sad
tear2 = c.create_polygon(240, 160,248, 150, 255, 160, fill='cornflower blue',outline='cornflower blue')#sad
#---------------------------------------------------------------------------------------
happy_L_eye= c.create_line(140, 140,155,130, 170, 140, width=5,smooth=1)#happy
happy_R_eye= c.create_line(230, 140,245,130, 260, 140, width=5,smooth=1)#happy
#----------------------------------------------------------------------------------
closed_L_eye= c.create_line(145, 140, 170, 140, width=5, )#blink
closed_R_eye= c.create_line(230, 140, 255, 140, width=5)#blink
#-------------------------------------------------------------------------------
normal_L_eye = c.create_oval(155, 120, 165, 155, outline='black', fill='black')#normal
normal_R_eye = c.create_oval(235, 120, 245, 155, outline='black', fill='black')#normal
#----------------------------------------------------------------------------------
Mouth_p1  = c.create_oval(156, 165, 243, 175,  fill='DarkOrange2',outline='DarkOrange2')
Mouth_p2= c.create_polygon(155, 170,200, 145, 245, 170, fill='orange')
Mouth_p3= c.create_polygon(200, 170,200, 145, 244, 170, fill='dark orange')
#------------------------------------------------------------------------
AngryMouth_p1= c.create_polygon(155, 170,200, 145, 200, 160, fill='orange')#angry
AngryMouth_p2= c.create_polygon(200, 160,200, 145, 244, 170, fill='dark orange')#angry
AngryMouth_p3= c.create_polygon(155, 170,200, 180, 244, 170,200,190 ,fill='dark orange')#angry
AngryMouth_p4= c.create_polygon(155, 170,200, 160, 244, 170,200,180 ,fill='red3')#angry
AngryMouth_p5= c.create_polygon(155, 170,200, 160, 244, 170 ,fill='red4',outline ='red4')#angry
Angryline= c.create_line(250, 100,260,90, 250, 80, width=5,fill='red')#angry
Angryline2= c.create_line(260, 71,270,84, 280, 74, width=5,fill='red')#angry
Angryline3= c.create_line(258, 110,269,98,280,110, width=5,fill='red')#angry
Angryline4= c.create_line(287, 84,275,92,285,105, width=5,fill='red')#angry

#-------------------------------------------------------------------------
arm_l1 = c.create_oval(75, 180, 95, 210, outline='black', fill='black')
arm_l2 = c.create_oval(45, 300, 55, 340, outline='black', fill='black')
arm_l3 = c.create_line(90, 180, 50, 200, 50, 330, smooth=1, width=12)
arm_l4 = c.create_line(90, 180, 70, 200, 50, 330, smooth=1, width=12)
arm_l5 = c.create_line(90, 180, 90, 200, 50, 330, smooth=1, width=12)
#-------------------------------------------------------------------------------
arm_r1 = c.create_oval(305, 180, 320, 310, outline='black', fill='black')
arm_r2 = c.create_oval(345, 300, 355, 340, outline='black', fill='black')
arm_r3 = c.create_line(310, 180, 350, 200, 350, 330, smooth=1, width=12)
arm_r4 = c.create_line(310, 180, 336, 200, 350, 330, smooth=1, width=12)
arm_r5 = c.create_line(310, 180, 315, 200, 350, 330, smooth=1, width=12)
#------------------------------------------------------------------------------
c.itemconfigure(closed_L_eye, state=HIDDEN)
c.itemconfigure(closed_R_eye, state=HIDDEN)
c.itemconfigure(Angryline, state=HIDDEN)
c.itemconfigure(Angryline2, state=HIDDEN)
c.itemconfigure(Angryline3, state=HIDDEN)
c.itemconfigure(Angryline4, state=HIDDEN)
c.itemconfigure(tear, state=HIDDEN)
c.itemconfigure(tear2, state=HIDDEN)
c.itemconfigure(sad_L_eye, state=HIDDEN)
c.itemconfigure(sad_R_eye, state=HIDDEN)
c.itemconfigure(happy_L_eye, state=HIDDEN)
c.itemconfigure(happy_R_eye, state=HIDDEN)
c.itemconfigure(angry_RR_eye, state=HIDDEN)
c.itemconfigure(angry_LL_eye, state=HIDDEN)
c.itemconfigure(AngryMouth_p1, state=HIDDEN)
c.itemconfigure(AngryMouth_p2, state=HIDDEN)
c.itemconfigure(AngryMouth_p3, state=HIDDEN)
c.itemconfigure(AngryMouth_p4, state=HIDDEN)
c.itemconfigure(AngryMouth_p5, state=HIDDEN)
c.pack()


def close_eye():
    c.itemconfigure(normal_L_eye, state=HIDDEN)
    c.itemconfigure(normal_R_eye, state=HIDDEN)
    c.itemconfigure(closed_L_eye, state=NORMAL)
    c.itemconfigure(closed_R_eye, state=NORMAL)

def open_eye():
    c.itemconfigure(normal_L_eye, state=NORMAL)
    c.itemconfigure(normal_R_eye, state=NORMAL)
    c.itemconfigure(closed_L_eye, state=HIDDEN)
    c.itemconfigure(closed_R_eye, state=HIDDEN)

    
def blink():
    close_eye()
    root.after(500, open_eye)
    root.after(3000, blink)
    
def show_happy(event):
    if (20 <= event.x <= 350) and (20 <= event.y <= 350):
        c.itemconfigure(happy_L_eye, state=NORMAL)
        c.itemconfigure(happy_R_eye, state=NORMAL)
#---------------------------------------------------
        c.itemconfigure(AngryMouth_p1, state=HIDDEN)
        c.itemconfigure(AngryMouth_p2, state=HIDDEN)
        c.itemconfigure(AngryMouth_p3, state=HIDDEN)
        c.itemconfigure(AngryMouth_p4, state=HIDDEN)
        c.itemconfigure(AngryMouth_p5, state=HIDDEN)
        c.itemconfigure(Angryline, state=HIDDEN)
        c.itemconfigure(Angryline2, state=HIDDEN)
        c.itemconfigure(Angryline3, state=HIDDEN)
        c.itemconfigure(Angryline4, state=HIDDEN)
#---------------------------------------------------
        c.itemconfigure(normal_L_eye, state=HIDDEN)
        c.itemconfigure(normal_R_eye, state=HIDDEN)
#--------------------------------------------------------------    
        c.itemconfigure(tear, state=HIDDEN)
        c.itemconfigure(tear2, state=HIDDEN)
        c.itemconfigure(sad_L_eye, state=HIDDEN)
        c.itemconfigure(sad_R_eye, state=HIDDEN)
#------------------------------------------------------------
#-----------------------------------------------------
        c.itemconfigure(angry_RR_eye, state=HIDDEN)
        c.itemconfigure(angry_LL_eye, state=HIDDEN)
#--------------------------------------------------------------
        c.itemconfigure(closed_L_eye, state=HIDDEN)
        c.itemconfigure(closed_R_eye, state=HIDDEN)
#--------------------------------------------------------------
        c.b == False
        return
def sad():
    if c.happy_level == 0:
        c.itemconfigure(happy_L_eye, state=HIDDEN)
        c.itemconfigure(happy_R_eye, state=HIDDEN)
#---------------------------------------------------
        c.itemconfigure(AngryMouth_p1, state=HIDDEN)
        c.itemconfigure(AngryMouth_p2, state=HIDDEN)
        c.itemconfigure(AngryMouth_p3, state=HIDDEN)
        c.itemconfigure(AngryMouth_p4, state=HIDDEN)
        c.itemconfigure(AngryMouth_p5, state=HIDDEN)
        c.itemconfigure(Angryline, state=HIDDEN)
        c.itemconfigure(Angryline2, state=HIDDEN)
        c.itemconfigure(Angryline3, state=HIDDEN)
        c.itemconfigure(Angryline4, state=HIDDEN)
#---------------------------------------------------
        c.itemconfigure(normal_L_eye, state=HIDDEN)
        c.itemconfigure(normal_R_eye, state=HIDDEN)
#--------------------------------------------------------------    
        c.itemconfigure(tear, state=NORMAL)
        c.itemconfigure(tear2, state=NORMAL)
        c.itemconfigure(sad_L_eye, state=NORMAL)
        c.itemconfigure(sad_R_eye, state=NORMAL)
#------------------------------------------------------------
#-----------------------------------------------------
        c.itemconfigure(angry_RR_eye, state=HIDDEN)
        c.itemconfigure(angry_LL_eye, state=HIDDEN)
#--------------------------------------------------------------
        c.itemconfigure(closed_L_eye, state=HIDDEN)
        c.itemconfigure(closed_R_eye, state=HIDDEN)
#--------------------------------------------------------------
    else:
        c.happy_level -= 1
    root.after(5000, sad)
def angry():
    if not c.angry:
        c.itemconfigure(AngryMouth_p1, state=HIDDEN)
        c.itemconfigure(AngryMouth_p2, state=HIDDEN)
        c.itemconfigure(AngryMouth_p3, state=HIDDEN)
        c.itemconfigure(AngryMouth_p4, state=HIDDEN)
        c.itemconfigure(AngryMouth_p5, state=HIDDEN)
        c.itemconfigure(Angryline, state=HIDDEN)
        c.itemconfigure(Angryline2, state=HIDDEN)
        c.itemconfigure(Angryline3, state=HIDDEN)
        c.itemconfigure(Angryline4, state=HIDDEN)
#---------------------------------------------------
#-----------------------------------------------------
        c.itemconfigure(angry_RR_eye, state=HIDDEN)
        c.itemconfigure(angry_LL_eye, state=HIDDEN)
#--------------------------------------------------------------
        c.itemconfigure(closed_L_eye, state=HIDDEN)
        c.itemconfigure(closed_R_eye, state=HIDDEN)
#--------------------------------------------------------------
        c.angry = True
    else:
        #*****************************
        c.itemconfigure(happy_L_eye, state=HIDDEN)
        c.itemconfigure(happy_R_eye, state=HIDDEN)
#---------------------------------------------------
        c.itemconfigure(AngryMouth_p1, state=NORMAL)
        c.itemconfigure(AngryMouth_p2, state=NORMAL)
        c.itemconfigure(AngryMouth_p3, state=NORMAL)
        c.itemconfigure(AngryMouth_p4, state=NORMAL)
        c.itemconfigure(AngryMouth_p5, state=NORMAL)
        c.itemconfigure(Angryline, state=NORMAL)
        c.itemconfigure(Angryline2, state=NORMAL)
        c.itemconfigure(Angryline3, state=NORMAL)
        c.itemconfigure(Angryline4, state=NORMAL)
#---------------------------------------------------
        c.itemconfigure(normal_L_eye, state=HIDDEN)
        c.itemconfigure(normal_R_eye, state=HIDDEN)
#--------------------------------------------------------------    
        c.itemconfigure(tear, state=HIDDEN)
        c.itemconfigure(tear2, state=HIDDEN)
        c.itemconfigure(sad_L_eye, state=HIDDEN)
        c.itemconfigure(sad_R_eye, state=HIDDEN)
#------------------------------------------------------------
#-----------------------------------------------------
        c.itemconfigure(angry_RR_eye, state=NORMAL)
        c.itemconfigure(angry_LL_eye, state=NORMAL)
        c.angry = False
        c.b == False
        
def cheeky(event):
    angry()
    hide_happy(event)
    c.b == False
    root.after(500, angry)
    return

def blink():
    close_eye()
    root.after(250, open_eye)
    root.after(3000, blink)
    if not c.eyes_crossed :
        c.eyes_crossed = True
    else:
        c.eyes_crossed = False

def hide_happy(event):
    c.itemconfigure(AngryMouth_p1, state=HIDDEN)
    c.itemconfigure(AngryMouth_p2, state=HIDDEN)
    c.itemconfigure(AngryMouth_p3, state=HIDDEN)
    c.itemconfigure(AngryMouth_p4, state=HIDDEN)
    c.itemconfigure(AngryMouth_p5, state=HIDDEN)
    c.itemconfigure(Angryline, state=HIDDEN)
    c.itemconfigure(Angryline2, state=HIDDEN)
    c.itemconfigure(Angryline3, state=HIDDEN)
    c.itemconfigure(Angryline4, state=HIDDEN)
#---------------------------------------------------
    c.itemconfigure(normal_L_eye, state=NORMAL)
    c.itemconfigure(normal_R_eye, state=NORMAL)
#--------------------------------------------------------------    
    c.itemconfigure(tear, state=HIDDEN)
    c.itemconfigure(tear2, state=HIDDEN)
    c.itemconfigure(sad_L_eye, state=HIDDEN)
    c.itemconfigure(sad_R_eye, state=HIDDEN)
#------------------------------------------------------------
    c.itemconfigure(happy_L_eye, state=HIDDEN)
    c.itemconfigure(happy_R_eye, state=HIDDEN)
#-----------------------------------------------------
    c.itemconfigure(angry_RR_eye, state=HIDDEN)
    c.itemconfigure(angry_LL_eye, state=HIDDEN)
#--------------------------------------------------------------
    c.itemconfigure(closed_L_eye, state=HIDDEN)
    c.itemconfigure(closed_R_eye, state=HIDDEN)
#--------------------------------------------------------------
    c.b == True
    root.after(1000,bb(c.b))
    return

def bb(s):
    if s :
        blink()


c.bind('<Motion>', show_happy,)
c.bind('<Leave>', hide_happy,)
c.bind('<Double-1>', cheeky,)

# Initialize character state
c.happy_level = 10
c.eyes_crossed = False
c.angry = False
c.b = False

# Start blinking and sad functions with delays
root.after(5000, sad,)

root.mainloop()
