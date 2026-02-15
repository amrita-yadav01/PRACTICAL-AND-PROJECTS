public class expection {
    public static void main(String[]args){
        try {
            int a=10;
            int b=0;
            int value=a/b;
            System.out.println("result"+value);
        } catch (ArithmeticException e) {
            System.out.println("Exception caught: Division by zero is not allowed.");
        }finally{
            System.out.println("Finally block executed.");
        }
        System.out.println("Program continues after exception handling.");
    }
    
}
