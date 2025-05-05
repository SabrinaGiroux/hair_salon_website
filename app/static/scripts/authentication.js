let warningSection = document.querySelector(".user-profile .warning");

//check if all profile fields are filled
export function checkProfileFields() {
	let profileComplete = true;
	let profileFormInputs = document.querySelectorAll(".user-profile .profile-form .input-label input");
	profileFormInputs.forEach(input => {
		if(input.value === "" || input.value === null || input.value === undefined) {
			profileComplete = false;
		}
	});

	if (profileComplete) {
		warningSection.style.display = "none";
	} else {
		warningSection.textContent = "Please fill in all the fields to complete your profile.";
		warningSection.style.display = "block";
	}
}

// check if phone number has a valid format
export function checkPhoneNumber() {
	const phoneRegexPattern = /^(?:\(\d{3}\)|\d{3})[- ]?\d{3}[- ]?\d{4}$/;

	let phoneInputValue = document.querySelector(".user-profile #phone_number").value;

	if (phoneRegexPattern.test(phoneInputValue)) {
		warningSection.style.display = "none";
	} else {
		warningSection.textContent = "Please enter a valid phone number.";
		warningSection.style.display = "block";
	}
	
}