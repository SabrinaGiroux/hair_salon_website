import { setupTabs } from './admin.js';
import { checkPhoneNumber, checkProfileFields } from './authentication.js';
import { filterAppointments, sortAppointments } from './appointments.js';

if (window.location.pathname.includes("admin")) {
	setupTabs();
}

if (window.location.pathname.includes("authentication")) {
	
	if (window.location.pathname.includes("profile")) {
		checkProfileFields();
		
		let userProfileForm = document.querySelector(".user-profile .profile-form");
		let userProfileFormBtn = document.querySelector(".user-profile .profile-form input[type='submit']");
		userProfileFormBtn.addEventListener("click", e => {checkPhoneNumber(e, userProfileForm)});
	}
}

if (window.location.pathname.includes("appointments")) {
	filterAppointments();
	sortAppointments();
}