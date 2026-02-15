public class prints {
    public static void main(String[]args){
        for(int line=1;line<=4;line++){
            for(int star=1;star<=line;star++){
                System.out.print("*");
            }
            System.out.println();
        }
        int v=4;
        for(int n=1;n<=4;n++){
            for(int pri=1;pri<=4-n+1;pri++){
                System.out.print("*");
            }
            System.out.println();
        }

        int n=4 ;
        for(int line=1;line<=n;line++){
            for(int star=1;star<=line;star++){
                System.out.print(star);
            }
            System.out.println();
        }
        int ns=6;
        char ch='A';
        for(int line=1;line<=ns;line++){
            for(int star=1;star<=line;star++){
                System.out.print(ch);
                ch++;

            }
            System.out.println();
        }
    }
}
