

export function toggleStar() {
    let starIcons = document.querySelectorAll('.star-icon')
    let starRadios = document.querySelectorAll('.star-radio')

    starRadios.forEach(radio => 
        radio.addEventListener('click', ()=>{
            resetStarIcons()
            // find appropiate star
            let starIcon = document.getElementById("icon-"+radio.id)
            starIcon.src="../static/images/star-filled.svg"
            starIcon.style.opacity='100%'
        
        })
    )
    

    function resetStarIcons(){
        starIcons.forEach(star => {
            star.src="../static/images/star.svg"
            star.style.opacity='20%'
        })
    }
}
    