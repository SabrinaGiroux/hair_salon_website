//check if all profile fields are filled
export function checkProfileFields() {
	let profileComplete = true;
	let profileFormInputs = document.querySelectorAll(".user-profile .profile-form .input-label input");
	profileFormInputs.forEach(input => {
		if(input.value === "" || input.value === null || input.value === undefined) {
			profileComplete = false;
		}
	});

	let warningSection = document.querySelector(".user-profile .warning");
	if (profileComplete) {
		warningSection.style.display = "none";
	} else {
		warningSection.style.display = "block";
	}
}