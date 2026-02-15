class Students {

    int id;
    String name;
    int age;

    // Default constructor
    Students() {
        id = 0;
        name = "Not Assigned";
        age = 0;
    }

    // Parameterized constructor with two parameters
    Students(int i, int a) {
        id = i;
        name = "Neha";
        age = a;
    }

    // Parameterized constructor with three parameters
    Students(int i, String s, int a) {
        id = i;
        name = s;
        age = a;
    }

    void display() {
        System.out.println("ID: " + id);
        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
        System.out.println();
    }

    public static void main(String[] args) {

        Students s1 = new Students();                 
        Students s2 = new Students(101, 19);          
        Students s3 = new Students(102, "Rahul", 20); 

        s1.display();
        s2.display();
        s3.display();
    }
}
