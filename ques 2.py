#program which accepts length and width of rectangleand prints area

def Area(Radius,PI):
    
    Result=PI*Radius*Radius
    return Result

def main():
    R=int(input("enter radius"))
    PI=3.14
    Ans=Area(R,PI)
    print(Ans) 
        
if __name__=="__main__":
        main()
