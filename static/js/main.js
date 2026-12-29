
document.getElementById("fontchange").addEventListener("click", f);
let i = 0;
function f () {
let t = ["Georgia", "Arial", "Times New Roman", "Helvetica", "Verdana", "Garamond", "Open Sans", "Roboto"];
const f = document.getElementById("b2");
if (i>7) {
i = 0;
}
f.style.fontFamily = t[i];
document.getElementById("fontchange").innerHTML = t[i];
i++;

}

/* Open when someone clicks on the span element */
function openNav() {
  document.getElementById("myNav").style.height = "100%";
}

/* Close when someone clicks on the "x" symbol inside the overlay */
function closeNav() {
  document.getElementById("myNav").style.height = "0%";
}

document.getElementById("button").addEventListener("click", vid);
let CurrentIndex = 1;
function vid () {

    const result1 = 'https://www.youtube.com/embed/uMqtWYAKF1U?si=ioEuAF2gDN7_Jcke'

    const result2 = 'https://www.youtube.com/embed/XSr-DIVZqI0?si=_YifSqU8kDODmswm'

    const result3 = 'https://www.youtube.com/embed/thEosG1PnTc?si=CsrWUAgJavH7MvpK'

  let s = [result1, result2, result3]

  if (CurrentIndex > 2) {
	CurrentIndex = 0;
  }
  document.getElementById("vid1").setAttribute("src", s[CurrentIndex]) 
  CurrentIndex++
}
