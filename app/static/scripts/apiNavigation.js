let userMethods = document.querySelector(".methods__users");
let appointmentMethods = document.querySelector(".methods__appointments");
let reportMethods = document.querySelector(".methods__reports");
let apiServicesNav = document.querySelector(".api-container__services-nav");


export function apiRequestTabs(){

	apiServicesNav.addEventListener('click', e => {displayService(e)});
}

function displayService(e){
	let chosenService = e.target.textContent;
	let focusedTab = e.target;

	if (chosenService === "Users") displayUsersApi()
	if (chosenService === "Appointments") displayAppointmentsApi()
	if (chosenService === 'Reports') displayReportsApi()
	
	colorFocusedTab(focusedTab)
}

function displayUsersApi(){
	userMethods.classList.remove("hidden");
	appointmentMethods.classList.add("hidden");
	reportMethods.classList.add("hidden");
}


function displayAppointmentsApi(){
	userMethods.classList.add("hidden");
	reportMethods.classList.add("hidden");
	appointmentMethods.classList.remove("hidden");
	
}

function displayReportsApi(){
	userMethods.classList.add("hidden");
	appointmentMethods.classList.add("hidden");
	reportMethods.classList.remove("hidden");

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