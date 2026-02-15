// a) Write a Java program to implement methods with variable length

// arguments
// b) Create a class Person where this keyword is used to differentiate
// between class variables and method parameters.
// c) Create a Counter class with a static field to count the number of
// objects created. Implement a static method to get the count.


public class pratical4{
    static int display(int ...arr){
        int value=0;
        for(int a : arr){
            value+=a;

        }
        return value;
    }
    public static void main (String [] args){
        System.out.println("the sum of two number is " +display(2,4));
        System.out.println("the sum of three number is " +display(2,4,3));
        System.out.println("the sum of four number is " +display(2,4,5,4));
        System.out.println("the sum of five number is " +display(2,4,7,6,9));

    }
}