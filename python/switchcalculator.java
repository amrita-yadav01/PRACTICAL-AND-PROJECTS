
import java.util.Scanner;

public class switchcalculator {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.println("enter 1st num:");
        int a = sc.nextInt();
        System.out.println("enter 2nd num:");
        int b = sc.nextInt();
        System.out.println("enter operator:");
        char ch = sc.next().charAt(0);
        
        switch (ch){
            case '+' :System.out.println("addition of two number:" + (a+b));
                        break;
            case '-' :System.out.println("sub of two number:" + (a-b));
                        break;
            case '*' :System.out.println("multiplication of two number:" + (a*b));
                        break;
            case '%' :System.out.println("reaminder of two number:" + (a%b));
                        break;
            case '/' :System.out.println("div of two number:" + (a/b));
                        break;
            default  :System.out.println("wrong operator");
            
        }
        

    }
    
}
