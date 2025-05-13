let approvedAppointments = [];
let closedAppointments = [];
let cancelledAppointments = [];
let pendingAppointments = [];

export function filterAppointments(){
	let appointmentsTableBody = document.querySelector('.appointments-list table tbody');
	classAppointmentsByStatus(appointmentsTableBody)

	applyStatusFilter(appointmentsTableBody);
	applySpecialistsFilter(appointmentsTableBody)
	applyDateFilter(appointmentsTableBody)
}

function applyStatusFilter(tableBody){
	let statusFilter = document.querySelectorAll(".filter-type__status input[type='checkbox']");
	let checkedFilters = []

	Array.from(statusFilter).forEach(filter =>{
		if (filter.checked) checkedFilters.push(filter.value)
		filter.addEventListener('click', e=>{
			if (e.target.checked) {
				checkedFilters.push(e.target.value)
            } else {
				//  remove filter value from checkedFilter
                const index = checkedFilters.indexOf(e.target.value); // returns -1 if filter not found
                if (index > -1) {
                    checkedFilters.splice(index, 1);
                }
			}

			tableBody.innerHTML = '';
			checkedFilters.forEach(checkedFilter => {
				if (checkedFilter == 'approved') displaySelectedStatusAppointment(tableBody, approvedAppointments)
				if (checkedFilter == 'closed') displaySelectedStatusAppointment(tableBody, closedAppointments)
				if (checkedFilter == 'cancelled') displaySelectedStatusAppointment(tableBody, cancelledAppointments)
				if (checkedFilter == 'pending') displaySelectedStatusAppointment(tableBody, pendingAppointments)
			});
		});
	});
}

function applySpecialistsFilter(tableBody) {
    let specialistsFilter = document.querySelectorAll(".filter-type__specialists input[type='checkbox']");
    let checkedSpecialists = [];
    let initialTableBodyHTML = tableBody.innerHTML; // Store the initial HTML

    Array.from(specialistsFilter).forEach(filter => {
        if (filter.checked) {
            checkedSpecialists.push(filter.value);
        }
        filter.addEventListener('click', () => {
            if (filter.checked) {
                checkedSpecialists.push(filter.value);
            } else {
                const index = checkedSpecialists.indexOf(filter.value);
                if (index > -1) {
                    checkedSpecialists.splice(index, 1);
                }
            }

            tableBody.innerHTML = initialTableBodyHTML;
            let tableBodyCopy = tableBody.cloneNode(true); // create a deep copy

			// clear table
            tableBody.innerHTML = '';

			// only add rows if specialist in that row was checked
            checkedSpecialists.forEach(checkedFilter => {
                Array.from(tableBodyCopy.children).forEach(tr => {
                    if (tr.children[3].textContent.trim() === checkedFilter) {
                        tableBody.appendChild(tr.cloneNode(true));
                    }
                });
            });
        });
    });

    // Initial filtering on page load:
    let tableBodyCopy = tableBody.cloneNode(true);
    tableBody.innerHTML = '';

    checkedSpecialists.forEach(checkedFilter => {
        Array.from(tableBodyCopy.children).forEach(tr => {
            if (tr.children[3].textContent.trim() === checkedFilter) {
                tableBody.appendChild(tr.cloneNode(true));
            }
        });
    });
    initialTableBodyHTML = tableBody.innerHTML; //store after initial filter
}

function applyDateFilter(tableBody) {
    const startDateInput = document.getElementById('filter-date-start');
    const endDateInput = document.getElementById('filter-date-end');
    let initialTableBodyHTML = tableBody.innerHTML; // Store initial HTML for resetting

    startDateInput.addEventListener('change', filterByDate);
    endDateInput.addEventListener('change', filterByDate);

    function filterByDate() {
        const startDate = new Date(startDateInput.value);
        const endDate = new Date(endDateInput.value);

        tableBody.innerHTML = initialTableBodyHTML; // Reset to the initial HTML
        let tableBodyCopy = tableBody.cloneNode(true);

        // Clear the table
        tableBody.innerHTML = '';

        Array.from(tableBodyCopy.children).forEach(tr => {
            let dateCell = tr.children[0];
            if (dateCell) {
                const rowDate = new Date(dateCell.textContent.trim());

                // Filter the row based on the date range
				// Handles cases where start date or end date are not entered
                if ((!startDateInput.value || rowDate >= startDate) &&
                    (!endDateInput.value || rowDate <= endDate)) {
                    tableBody.appendChild(tr.cloneNode(true));
                }
            }
        });
    }
}




function classAppointmentsByStatus(tableBody){
	Array.from(tableBody.children).forEach( row =>{
		Array.from(Array.from(row.children)).forEach((td, index) => {
			if (index == 5){
				let status = td.firstChild.textContent;
				if (status == 'approved') approvedAppointments.push(row)
				if (status == 'closed') closedAppointments.push(row)
				if (status == 'cancelled') cancelledAppointments.push(row)
				if (status == 'pending') pendingAppointments.push(row)
			}
		})
		
	});
}

function displaySelectedStatusAppointment(tableBody, arrayOfRows) {
    tableBody.innerHTML = tableBody.innerHTML;

    arrayOfRows.forEach(row => {
        tableBody.appendChild(row);
    });
}


export function sortAppointments() {
    const tableHeaders = document.querySelectorAll('thead th');
    const tbody = document.querySelector('tbody');

    tableHeaders.forEach((header, columnIndex) => {
        const sortArrows = header.querySelector('.sort-arrows');

        const arrowUp = sortArrows.querySelector('.arrow-up');
        const arrowDown = sortArrows.querySelector('.arrow-down');

        header.addEventListener('click', (e) => {
			// only take into account if user click on arrows
			if (e.target != arrowUp && e.target != arrowDown) {
				return;
			}
			
            const sortDirection = (e.target == arrowUp) ? 'asc' : 'desc';
            const rows = Array.from(tbody.querySelectorAll('tr'));

            // Sort the rows based on the content of the clicked column
            rows.sort((rowA, rowB) => {

				//handle date column
				const dateA = new Date(rowA.querySelectorAll('td')[columnIndex].textContent.trim());
				const dateB = new Date(rowB.querySelectorAll('td')[columnIndex].textContent.trim());

				//handle time column
				const timeValueA = rowA.querySelectorAll('td')[columnIndex].textContent.trim();
				const timeValueB = rowB.querySelectorAll('td')[columnIndex].textContent.trim();

				// Split the time value into time and meridiem (e.g "10:30 AM" => ["10:30", "AM"])
				const [timeA, meridiemA] = timeValueA.split(' ');
				const [timeB, meridiemB] = timeValueB.split(' ');

				// Split the time into hours and minutes
				const [hoursA, minutesA] = timeA.split(':');
				const [hoursB, minutesB] = timeB.split(':');

				// Convert to 24-hour format
				let hour24A = parseInt(hoursA) + (meridiemA === 'PM' && parseInt(hoursA) !== 12 ? 12 : 0);
				let hour24B = parseInt(hoursB) + (meridiemB === 'PM' && parseInt(hoursB) !== 12 ? 12 : 0);

				//Convert time to decimal
				const decimalTimeA = parseFloat(hour24A) + (parseFloat(minutesA) / 60);
				const decimalTimeB = parseFloat(hour24B) + (parseFloat(minutesB) / 60);

				// Compare the values based on the sort direction
				if (sortDirection === 'asc') {
					if (columnIndex === 0) { // Date column
						return dateA - dateB;
					} else if (columnIndex === 1) { // Time column
						return decimalTimeA - decimalTimeB;
					}
					return rowA.cells[columnIndex].textContent.localeCompare(rowB.cells[columnIndex].textContent);
				} else if (sortDirection === 'desc') {
					if (columnIndex === 0) { // Date column
						return dateB - dateA;
					} else if (columnIndex === 1) { // Time column
						return decimalTimeB - decimalTimeA;
					}
					return rowB.cells[columnIndex].textContent.localeCompare(rowA.cells[columnIndex].textContent);
				}
			
            });

            // Remove existing rows
            while (tbody.firstChild) {
                tbody.removeChild(tbody.firstChild);
            }

            // Append the sorted rows
            rows.forEach(row => tbody.appendChild(row));
        });
    });
}