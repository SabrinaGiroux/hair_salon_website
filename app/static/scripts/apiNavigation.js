let userMethods = document.querySelector(".methods__users");
let appointmentMethods = document.querySelector(".methods__appointments");
let apiServicesNav = document.querySelector(".api-container__services-nav");


export function apiRequestTabs(){

	apiServicesNav.addEventListener('click', e => {displayService(e)});
}

function displayService(e){
	let chosenService = e.target.textContent;
	let focusedTab = e.target;

	if (chosenService === "Users") displayUsersApi()
	if (chosenService === "Appointments") displayAppointmentsApi()
	
	colorFocusedTab(focusedTab)
}

function displayUsersApi(focusedTab){
	userMethods.style.display = "block";
	appointmentMethods.style.display = "none";
}


function displayAppointmentsApi(focusedTab){
	appointmentMethods.style.display = "block";
	userMethods.style.display = "none";
}

function colorFocusedTab(focusedTab){
	Array.from(apiServicesNav.children).forEach(navElement =>{
		if (navElement == focusedTab ){
			navElement.classList.add("focused")
		} else {
			navElement.classList.remove("focused")
		}
	})
}