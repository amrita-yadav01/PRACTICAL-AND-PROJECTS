import java.util.Scanner;

public class ternary {
    public static void main(String args[]){

    

    Scanner sc = new Scanner(System.in);
    System.out.println("enter a num:");    
    int number = sc.nextInt();
    String type = ((number%2)==0)?"even":"odd";
    System.out.println(type);

    System.out.println("enter your marks");
    int marks = sc.nextInt();
    String report = marks>=33 ?"pass" : "fail" ;
    System.out.println("your report:" + report);

    }
}



