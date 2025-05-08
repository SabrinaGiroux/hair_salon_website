

export function toggleStar() {
    let starIcons = document.querySelectorAll('.star-icon')
    let starRadios = document.querySelectorAll('.star-radio')
    let reportRating = document.getElementById('report-rating')

    starRadios.forEach((radio, index) => 
        radio.addEventListener('click', ()=>{
            resetStarIcons()
  
            // fill in each star from clicked index to index 0
            for(let i=index+1; i>0, i--;){
                starIcons[i].src="../static/images/star-filled.svg"
                starIcons[i].style.opacity='100%'
            }
            reportRating.textContent = `(${starRadios[index].value}/5)`
        })
        
    )
    

    function resetStarIcons(){
        starIcons.forEach(star => {
            star.src="../static/images/star.svg"
            star.style.opacity='20%'
        })
    }
}
    