#

#program which accepts length and width of rectangleand prints area

def Area(length,width):
    
    Result=length*width
    return Result

def main():
    l=int(input("enter length"))
    w=int(input("enter width"))

    Ans=Area(l,w)
    print(Ans) 
        
if __name__=="__main__":
        main()
