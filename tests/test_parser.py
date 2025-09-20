from utils import Parser


def test_001():
    """Test basic class with main method"""
    source = """class Program { static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_002():
    source = """class Program { static int main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_003():
    source = """class Program { static float main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_004():
    source = """class Program { static string main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_005():
    source = """class Program { string main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_006():
    source = """class Program { Dummy main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_007():
    source = """class Program { boolean main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_008():
    source = """class Program { static int a,b,c; int main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_009():
    source = """class Program { static int a := 1; int main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_010():
    source = """class Program { static int a := 1, b; int main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_011():
    source = """class Program { static int a := 1, b := 5; final float c := 0.5; int main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_012():
    source = """class Program { 
                        static int a := 1, b := 5; 
                        final float c := 0.5; 
                        final static float c := 0.5, d := 1.4e5;
                        int main() {} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_013():
    source = """class Program { 
                        int main(int a) {} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_014():
    source = """class Program { 
                        int main(int a; float c) {} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_015():
    source = """class Program { 
                        void main(Dummy a; float c) {} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_016():
    source = """class Program { 
                        void main(Dummy a; float c) {int sum; float test := 1e5;} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_017():
    source = """class Program { 
                        void main(Dummy &a; float c) {int sum; float test := 1e5;} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_018():
    source = """class Program {
                        int & a := 1;
                        int b := a;
                        int[3] arr := {1,2,3};
                        void main(Dummy &a; float c) {int sum; float test := 1e5;} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_019():
    source = """class Program { 
                        static int a := 1 + 3; 
                        final float c := 0.5 + 1.3; 
                        final static float c := 0.5, d := 1.4e5;
                        int main() {} 
                        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_020():
    """Test final attribute declaration"""
    source = """class Constants { final float PI := 3.14159; static void main() {} }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_021():
    source = """class Dummy { int x := 1; """  # Thiếu dấu }
    expected = "Error on line 1 col 26: <EOF>"
    assert Parser(source).parse() == expected


def test_022():
    source = """class Math { int add(int a; int b) { bool a := a > 5 || b < 3; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_023():
    source = """class Dummy { int x; static void main() { x := 42; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_024():
    """Test class with string attribute"""
    source = """class Dummy { string name; static void main() { name := "Alice"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_025():
    """Test array declaration and access"""
    source = """class Dummy {
        static void main() {
            int[3] arr := {1, 2, 3};
            int first;
            int second;
            first := second;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_026():
    source = """class Dummy {
        static void main() {
            int a;
            int x := 1;
            if (x > 0) then {
                a :=5;
            } else {
                a :=0;
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_027():
    source = """class Dummy {
        static void main() {
            int i;
            for i := 1 to 10 do {
                i := i + 1;
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_028():
    source = """class Dummy {
        static void main() {
            int x;
            for i := 10 downto 1 do {
                x := i + 1;
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_029():
    """Test string concatenation and object creation"""
    source = """class Dummy {
        static void main() {
            string result;
            Test obj;
            result := "Hello" ^ " " ^ "World";
            obj := new Test();
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_030():
    source = """class Shape {
                float length, width;
                float getArea() {}
                Shape(float length, width){
                    this.length := length;
                    this.width := width;
                }
            }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_031():
    source = """class Shape {
                float length, width;
                float getArea() {}
                Shape(float length, width){
                    this.length := length;
                    this.width := width;
                }
            }
            class Rectangle extends Shape {
                float getArea(){
                    return this.length * this.width;
                }
            }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_032():
    source = """class Triangle extends Shape {
    float getArea(){
        return this.length * this.width / 2;
    }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_033():
    source = """
    class Example2 {
        void main(){
            s := new Rectangle(3,4);
            s := new Triangle(3,4);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_034():
    source = """
    class Example2 {
        void main(){
            Shape s;
            s := new Rectangle(3,4);
            s := new Triangle(3,4);
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_035():
    source = """
        class MathUtils {
        static void swap(int & a; int & b) {
            int temp := a;
            a := b;
            b := temp;
        }
        
        static void modifyArray(int[5] & arr; int index; int value) {
            arr[index] := value;
        }
        
        static int & findMax(int[5] & arr) {
            int & max := arr[0];
            for i := 1 to 4 do {
                if (arr[i] > max) then {
                    max := arr[i];
                }
            }
            return max;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_036():
    source = """
        class MathUtils {
        static void change_array(int[5] & arr; int[5] & b) {
            arr[3 + x.foo(3)] := arr[b[0]] + 3;
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_037():
    source = """
        class Example1 {
        int factorial(int n){
            if n == 0 then return 1; else return n * this.factorial(n - 1);
        }
    
        void main(){
            int x;
            x := io.readInt();
            io.writeIntLn(this.factorial(x));
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected


def test_038():
    source = """
        class Shape {
            float length, width;
            float getArea() {}
            Shape(float length, width){
                this.length := length;
                this.width := width;
            }
        }
        
        class Rectangle extends Shape {
            float getArea(){
                return this.length * this.width;
            }
        }
        
        class Triangle extends Shape {
            float getArea(){
                return this.length * this.width / 2;
            }
        }
    """
    expected = "success"
    assert Parser(source).parse() == expected


def test_039():
    source = """
        class Rectangle {
        float length, width;
        static int count;
        
        Rectangle() {
            this.length := 1.0;
            this.width := 1.0;
            Rectangle.count := Rectangle.count + 1;
        }
        
        Rectangle(Rectangle other) {
            this.length := other.length;
            this.width := other.width;
            Rectangle.count := Rectangle.count + 1;
        }
        
        Rectangle(float length; float width) {
            this.length := length;
            this.width := width;
            Rectangle.count := Rectangle.count + 1;
        }
        
        ~Rectangle() {
            Rectangle.count := Rectangle.count - 1;
            io.writeStrLn("Rectangle destroyed");
        }
        
        float getArea() {
            return this.length * this.width;
        }
        
        static int getCount() {
            return Rectangle.count;
        }
    }
    
    class Example3 {
        void main() {
            Rectangle r1 := new Rectangle();           
            Rectangle r2 := new Rectangle(5.0, 3.0); 
            Rectangle r3 := new Rectangle(r2);       
            
            io.writeFloatLn(r1.getArea()); 
            io.writeFloatLn(r2.getArea()); 
            io.writeFloatLn(r3.getArea());
            io.writeIntLn(Rectangle.getCount());
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected


def test_040():
    source = r"""
        class StringBuilder {
        string & content;
        
        StringBuilder(string & content) {
            this.content := content;
        }
        
        StringBuilder & append(string & text) {
            this.content := this.content ^ text;
            return this;
        }
        
        StringBuilder & appendLine(string & text) {
            this.content := this.content ^ text ^ "\n";
            return this;
        }
        
        string & toString() {
            return this.content;
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected


def test_041():
    source = r"""
        class Example4 {
        void main() {
            # Reference variables
            int x := 10, y := 20;
            int & xRef := x;
            int & yRef := y;
            int & maxRef := MathUtils.findMax(numbers);
            int[5] numbers := {1, 2, 3, 4, 5};
            string text := "Hello";
            StringBuilder & builder := new StringBuilder(text);

            io.writeIntLn(xRef);  # 10
            io.writeIntLn(yRef);  # 20
            
            # Pass by reference
            MathUtils.swap(x, y);
            io.writeIntLn(x);  # 20
            io.writeIntLn(y);  # 10
            
            # Array references
            MathUtils.modifyArray(numbers, 2, 99);
            io.writeIntLn(numbers[2]);  # 99
            
            # Reference return
            io.writeIntLn(numbers[2]);  # 100
            maxRef := 100;
            # Method chaining with references
            builder.append(" ").append("World").appendLine("!");
            io.writeStrLn(builder.toString());  # "Hello World!\n"
        }
    }
    """
    expected = "success"
    assert Parser(source).parse() == expected


def test_042():
    """Test for loop with downto keyword"""
    source = """class Dummy {
        static void main() {
            int i;
            for i := 10 downto 1 do {
                io.writeInt(i);
            }
        }
    }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_043():
    source = r"""
        class Example4 {
        void main() {
            maxRef := 100;
            StringBuilder & builder := new StringBuilder(text);
            # Method chaining with references
            builder.append(" ").append("World").appendLine("!");
            io.writeStrLn(builder.toString());  # "Hello World!\n"
        }
    }
    """
    expected = "Error on line 5 col 26: &"
    assert Parser(source).parse() == expected


def test_044():
    source = """class Dummy { void main() { int x := 5; float y; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_045():
    source = """class Dummy { void main() { if true then { int x; x := 1; int y; } } }"""
    expected = "Error on line 1 col 58: int"
    assert Parser(source).parse() == expected


def test_046():
    source = """class Dummy { void main() { for i:=1 to 1 do { int x; x := 1; int y; } } }"""
    expected = "Error on line 1 col 62: int"
    assert Parser(source).parse() == expected


def test_047():
    source = """class Dummy { void main() { a:=1; b:=2; float c; } }"""
    expected = "Error on line 1 col 40: float"
    assert Parser(source).parse() == expected


def test_048():
    source = """class Dummy { void main() { { int x; x := 1; int y; } } }"""
    expected = "Error on line 1 col 45: int"
    assert Parser(source).parse() == expected


def test_049():
    source = """class Dummy { int main() { return 1; int x; } }"""
    expected = "Error on line 1 col 37: int"
    assert Parser(source).parse() == expected


def test_050():
    source = """class Dummy { void main() { int x; x := 1; final int y := 2; } }"""
    expected = "Error on line 1 col 43: final"
    assert Parser(source).parse() == expected


def test_051():
    source = """class Dummy { void main() { int x; x := 1; static int y := 2; } }"""
    expected = "Error on line 1 col 43: static"
    assert Parser(source).parse() == expected


def test_052():
    source = """class Dummy { void main() { int x; final int y := 2; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_053():
    source = """class Dummy { void main() { for i:=1 to 10 do { break; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_054():
    source = """class Dummy { void main() { for i:=1 to 10 do { continue; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_055():
    source = """class Dummy { void main() { for i:=1 to 10 do { if true then break; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_056():
    source = """class Dummy { void main() { for i:=1 to 10 do { if true then continue; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_057():
    source = """class Dummy { void main() { for i:=1 to 10 do { if i > 5 then break; else continue; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_058():
    source = """class Dummy { void main() { break; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_059():
    source = """class Dummy { void main() { continue; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_060():
    source = """class Dummy { void main() { if true then break; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_061():
    source = """class Dummy { void main() { if true then continue; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_062():
    source = """class Dummy { void main() { for i:=1 to 5 do { for j:=1 to 5 do { break; } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_063():
    source = """class Dummy { void main() { if true then { int x; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_064():
    source = """class Dummy { void main() { if false then {} else { float y; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_065():
    source = """class Dummy { void main() { for i:=1 to 1 do { string s; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_066():
    source = """class Dummy { void main() { if true then { int x; float y; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_067():
    source = """class Dummy { void main() { if true then { int x; x := 1; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_068():
    source = """class Test{void main(){if true then {int x;} else {float y;}}}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_069():
    source = """class Dummy { void main() { if true then { for i:=1 to 1 do { int x; } } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_070():
    source = """class Dummy { void main() { { int x; float y; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_071():
    source = """class Dummy { void main() { { final int x := 1; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_072():
    source = """class Dummy { void main() { int x; if true then { int x; } } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_073():
    source = """class Dummy { void main() { int x := (2 + 3) * 4; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_074():
    source = """class Dummy { void main() { int x := 2 + (3 * 4); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_075():
    source = """class Dummy { void main() { float x := 10 / (3 - 1); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_076():
    source = """class Dummy { void main() { boolean x := (1 > 2) || (3 < 4); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_077():
    source = """class Dummy { void main() { boolean x := !(true == false); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_078():
    source = """class Dummy { void main() { int[5] a; a[ (1+1) ] := 1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_079():
    source = """class Dummy { void foo(int a) {} void main() { this.foo((2*3)); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_080():
    source = """class Dummy { Test(int a){} void main() { Test t := new Test((1+2)); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_081():
    source = """class Dummy { void main() { int x := ((1+(2*3))-4)/5; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_082():
    source = """class Dummy { void main() { int x := -(2+3); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_083():
    source = """class A{} class Dummy { void main() { A obj; obj := nil; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_084():
    source = """class A{} class Dummy { void main() { A obj := nil; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_085():
    source = """class A{} class Dummy { void foo(A p){} void main() { this.foo(nil); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_086():
    source = """class A{} class Dummy { A main() { return nil; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_087():
    source = """class A{} class Dummy { void main() { A o; if o == nil then {} } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_088():
    source = """class A{} class Dummy { void main() { A o; if o != nil then {} } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_089():
    source = """class A{A a;} class T{void main(){A x; x.a := nil;}}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_090():
    source = """class A{} class Dummy { void main() { A[1] arr; arr[0] := nil; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_091():
    source = """class Test{void main(){int x := nil;}}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_092():
    source = """class A{} class Test{void main(){A x:=(nil);}}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_093():
    source = """class A{} class Test{void main(){A x:=(nil); if (a == 2 + 3) then {b:= 1;}}}"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_094():
    source = """
        class Test{
            void main(){A x:=(nil); 
                boolean a := true;
                if a then {b:= 1;}
            }
        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_095():
    source = """
        class Test{
            void main(){A x:=(nil); 
                boolean a := true;
                if a then {b:= 1;}
            }
        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_096():
    source = """
        class Test{
            void main(){
                A x := (nil); 
                int b := 2;
                int c := 0;
                int d := -2;
                boolean a := (b > 2) || (c <= 1) && (d < 0);
                if a then {x:= 1;}
            }
        }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_097():
    source = r"""class Dummy { string name; static void main() { name := "Alice" ^ "\t"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_098():
    source = r"""class Dummy { string name; static void main() { name := "Alice" ^ "\t" ^ "\n"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_099():
    source = r"""class Dummy { string name; static void main() { name := "Alice" ^ "\t" ^ "\n" ^ "hello \n"; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_100():
    source = r"""class Dummy { string name; static void main() { static name := "Alice" ^ "\t" ^ "\n" ^ "hello \n"; } }"""
    expected = "Error on line 1 col 48: static"
    assert Parser(source).parse() == expected


def test_101():
    source = r"""class Dummy { Animal[4] zoo; }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_102():
    source = """class MyClass { MyClass(other) {} }"""
    expected = "Error on line 1 col 29: )"
    assert Parser(source).parse() == expected


def test_103():
    source = """class Program { void main() { int x := 10 * (+2 - 1); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_104():
    source = """class Program { int main() { return +1; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_105():
    source = """class Program { void main() { int x := +5; } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_106():
    source = """class Program { void main() { boolean x := a < b < c; } }"""
    expected = "Error on line 1 col 49: <"
    assert Parser(source).parse() == expected


def test_107():
    source = """class Program { void main() { if (a == b == c) then {} } }"""
    expected = "Error on line 1 col 41: =="
    assert Parser(source).parse() == expected


def test_108():
    source = """class Program { void main() { boolean x := (a > b) && (b > c); } }"""
    expected = "success"
    assert Parser(source).parse() == expected


def test_109():
    source = """class MyClass { MyClass(MyClass other) {} }"""
    expected = "success"
    assert Parser(source).parse() == expected