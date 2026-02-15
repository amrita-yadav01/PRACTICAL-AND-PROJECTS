import java.util.*;
public class practical2 {
    public static void main(String[]args){
        Scanner sc = new Scanner(System.in);
        System.out.print("enter a number");
        //factorial of number
        int num=sc.nextInt();
        int value=1;
        for(int i=1;i<=num;i++){
            value*=i;
        }
        System.out.println(value);
        //Palindrome
        System.out.print("enter a number");
        int num2=sc.nextInt();
        int og=num2;
        int reversed =0;
        while(num2>0){
            int didgit=num2%10;
            reversed=reversed*10+didgit;
            num2=num2/10;
        }
        if(og==reversed){
            System.out.println("the number is palindrome ");

        }else{
            System.out.println("the number is not palindrome ");

        }
        //prime number;
        System.out.println("enter a number");
        int num3=sc.nextInt();
        boolean isprime=true;
        if(num3==2){
            System.out.println("the number is prime");
        
        }
        else{
            for(int i=2;i<=num3-1;i++){
                if(num3%i==0){
                    isprime =false;
                }


            }
        }
        if (isprime==false){
            System.out.println("the number is not prime");
        }
        else{
            System.out.println("the number is prime");
        }

        //armstrong number
        System.out.print("enter a number");
        int num4=sc.nextInt();
        int ogs= num4;
        int digit=0;
        int sum=0;
        while(num4>0){
            num4/=10;
            digit++;

        }
        int temp=ogs;
        while(temp>0){
            int digits=temp%10;
            sum+=Math.pow(digits,digit);
            temp=temp/10;

        }
        if(sum==ogs){
            System.out.println("the number is armstrong");

        }else{
            System.out.println("the number is not armstrong");
        }

        //to print day when the number between 1 tp 7 is entered
        System.out.print("enter a number between(1 to 7) : ");
        int days=sc.nextInt();
        switch(days){
            case 1:
                System.out.println("monday");
                break;
            case 2:
                System.out.println("tuesday");
                break;
            case 3:
                System.out.println("wednesday");
                break;
            case 4:
                System.out.println("thursday");
                break;
            case 5:
                System.out.println("friday");
                break;
            case 6:
                System.out.println("saturday");
                break;
            case 7:
                System.out.println("sunday");
                break;
            default:
                System.out.println("Invalid number! Please enter between 1 and 7.");

        }








    }
    
}
