public class stringquestion{
   
    public static double shortpath(String chars){
        int x=0,y=0;
        for(int i=0;i<chars.length();i++){
            char dir =chars.charAt(i);
            if(dir=='W'){
                x--;
            }
            else if(dir=='E'){
                x++;
            }
            else if(dir=='N'){
                y++;
            }
            else{
                y--;
            }


        }
        int x2=x*x;
        int y2=y*y;
        double valu=Math.sqrt(x2+y2);
        return valu;
    }
    //A robot moves in 4 directions (N, S, E, W).
    //Find the shortest straight-line distance from the origin.
    public static double robot(String robot){
        int x=0,y=0;
        for(int i=0;i<robots.length();i++){
            char value =robots.charAt(i);
            if(dir=='W'){
                x--;
            }
            else if(dir=='E'){
                x++;
            }
            else if(dir=='N'){
                y++;
            }
            else{
                y--;
            }


        }

    }
    public static void main(String[]args){
        //String chars="NESWWNNEEESS";
        String robots="ENWSWNEENNSSW";
        System.out.println(shortpath(chars));

    }
}