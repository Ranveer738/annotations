import cv2
import matplotlib.pyplot as plt

x=cv2.imread("example (1).jpg") 
y=cv2.cvtColor(x,cv2.COLOR_BGR2RGB)

h,w,c=y.shape
rw1,rh1=150,150
top_left1=(20,20)
bottom_right1=(top_left1[0]+rw1,top_left1[1]+rh1)
cv2.rectangle(y,top_left1,bottom_right1,(76,255,12),3)


rw2,rh2=200,250
top_left2=(w-rw2-20,h-rh2-20)
bottom_right2=(top_left2[0]+rw2,top_left2[1]+rh2)
cv2.rectangle(y,top_left2,bottom_right2,(100,245,17),4)

cx1=top_left1[0]+rw1//2
cy1=top_left1[1]+rh1//2
cv2.circle(y,(cx1,cy1),25,(125,230,189),cv2.FILLED)


cx2=top_left2[0]+rw2//2
cy2=top_left2[1]+rh2//2
cv2.circle(y,(cx2,cy2),25,(175,230,139),cv2.FILLED)

cv2.line(y,(cx1,cy1),(cx2,cy2),(138,197,236),8)

font=cv2.FONT_HERSHEY_COMPLEX
cv2.putText(y,"This is an image of human with his pet and friend",(cx1-40,cy1+40),font,2,(100,196,169),4,cv2.LINE_AA)

start=(w-50,20)
end=(w-50,h-20)
cv2.arrowedLine(y,start,end,(144,216,235),3,tipLength=0.1)
cv2.arrowedLine(y,end,start,(144,216,235),2,tipLength=0.1)
plt.figure(figsize=(15,14))
plt.imshow(y)
plt.title("annotated image")
plt.axis("off")
plt.show(   )


