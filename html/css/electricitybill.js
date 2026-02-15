function billcal(){
    let units=Number(document.getElementById("units").value);
    let result= 0;

    if (units<=100){
        result=units * 2;
    }else if(units <=200){
        result=100 *2 +(units-100)*3;
    }else{
        result=100*2 +100*3+(units-200)*5;
    }
    document.getElementById("result").innerHTML="Total bill mount is = "+result;

}