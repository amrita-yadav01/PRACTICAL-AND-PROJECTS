// let a=Number(document.getElementById("num1").value);
// let b=Number(document.getElementById("num2").value);
// let c =Number(document.getElementById("num3").value);
// let total=a+b+c;
// let average=total/3;
// let grade=""


function calgrade(){
    let a=Number(document.getElementById("num1").value);
    let b=Number(document.getElementById("num2").value);
    let c =Number(document.getElementById("num3").value);
    let total=a+b+c;
    let average=total/3;
    let grade=""

    if(average >= 75){
        grade="Distinction";
    }
    else if (average >=60 && average<75){
        grade="first class";
    }
    else if(average >=50 &&average<60){
        grade="second class";
    }
    else{
        grade="fail";
    } 
    document.getElementById("results").innerHTML="total marks=" + total + "<br> average = "+average+"<br>grade=" +grade
}
// <!-- Problem Statement
// Write a JavaScript program that:
// Accepts three subject marks of a student
// Uses a function to:
// Calculate the total marks
// Calculate the average marks
// Uses operators to perform calculations
// Uses control flow statements to determine the grade:
// Average ≥ 75 → Distinction
// Average ≥ 60 and < 75 → First Class
// Average ≥ 50 and < 60 → Second Class
// Average < 50 → Fail
// Displays total, average, and grade on the webpage -->