import java.util.Scanner;

public class breakusingfor {
    public static void main(String[] args) {
        /*for(int i =1;i<=5;i++){
            if(i==4){
                break;
            }
            System.out.println(i);
        }
        System.out.println("exiting the loop");*/

        Scanner sc = new Scanner(System.in);
        do { 
            System.out.print("enter the number: ");
            int n = sc.nextInt();
            if(n%10==0){
                break;
            }
            System.out.println(n);
            
        } while (true);
        
    }
    
}
