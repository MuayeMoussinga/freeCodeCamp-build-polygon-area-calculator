import string
key = string.ascii_uppercase

class Rectangle:
    #initialize 
    def __init__(self,*args):
        if not len(args):
            raise ValueError(f'At least one size')
        else:
            for i,size in enumerate(args):
                vars(self)[key[i]] = size

    def set_width(self,size):
        vars(self)[key[0]] = size

    def set_height(self,size):
        if len(vars(self))==1:
            vars(self)[key[0]] = size
        else:
            vars(self)[key[1]] = size

    def get_area(self):
        area = 1
        for i in range(1,3):
            area *= vars(self)[key[(i-1)%len(vars(self))]]
        return area

    def get_perimeter(self):
        return sum(2*vars(self)[key[(i-1)%len(vars(self))]] for i in range(1,3))

    def get_diagonal(self):
        return (sum(vars(self)[key[(i-1)%len(vars(self))]]**2 for i in range(1,3)))**0.5

    def __str__(self):
        if len(vars(self)) == 1:
           return f'Square(side={vars(self)[key[0]]})'
        else :
            width , height = vars(self).values()
            return f"Rectangle(width={width}, height={height})"

    def get_picture(self):
        display = ""
        try:
            width,height  = vars(self).values()
        except:
             width = vars(self)[key[0]]
             height = width

        if width>50 or height>50 :
            return f'Too big for picture.'
        
        match len(vars(self)):
            case 1:
                for i in range(0,width):
                    display += f"{'*'*width}\n"
            case 2:
                for i in range(0,height):
                    display += f"{'*'*width}\n"
        return str(display)

    def get_amount_inside(self,shape):
        #get information about shape
        try:
            width1,height1  = vars(shape).values()
        except:
             width1 = vars(shape)[key[0]]
             height1 = width1

        #get information about fit
        x = vars(self)[key[1]] // height1
        y = vars(self)[key[0]] // width1

        return x*y

class Square(Rectangle):
    def __init__(self,*args):
        super().__init__(*args)

    def set_side(self,side):
        vars(self)[key[0]] = side
    
    def get_amount_inside(*args):
        raise NotImplementedError("not implemented for square")
