import java.util.Scanner;

public class button {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.println("ENTER YOUR CASE;");
        int cases = sc.nextInt();
        switch(cases){
            case 1 :System.out.println("you are hired");
                        break;
            case 2 :System.out.println("you are fired");
                        break;
            case 3 :System.out.println("you are werid");
                        break;
            default :System.out.println("you are stupid");
                        break;

        }
        
    }
    
}
