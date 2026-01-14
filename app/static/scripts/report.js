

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
    
export function checkAppointment(){
    let select = document.getElementById("appointment-select")
    let reportForm = document.getElementById("new-report-form")
    let selectOptions = document.getElementsByClassName("appointment-option")

    let userType = document.getElementById("user-type").textContent
    
    let appointmentMsg = document.getElementById('new-report-title')
    let clientMsg = document.getElementById('client-msg')
    let staffMsg = document.getElementById('staff-msg')
    let hiddenAppointmentField = document.getElementById('appointment_id')
    

    select.addEventListener('change', (event)=> {
        reportForm.style.display = 'flex'

        let option = selectOptions[select.selectedIndex-1]
        let date = option.dataset.date
        let name = ""
        
        if (userType.trim() == "client"){
            name = "with " + option.dataset.staff
            clientMsg.textContent = `How was your appointment ${name} on ${date}?`
            clientMsg.style.display = 'block'
        }
        else if (userType.trim() == "staff"){
            name = "with " + option.dataset.client
            staffMsg.textContent = `How was your appointment ${name} on ${date}?`
            staffMsg.style.display = 'block'
        }



        hiddenAppointmentField.value = option.id
        appointmentMsg.textContent = `Appointment ${option.id}`
    })
}