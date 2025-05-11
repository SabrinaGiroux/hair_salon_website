export function setupTabs() {
    let tabs = document.querySelectorAll('.tab')
    let tab_buttons = document.querySelectorAll(".tab-button")

    // by default, have client tab showing when page is opened
    tab_buttons[0].classList.add('selected');
    tabs[0].classList.add('active');
    
    tab_buttons.forEach(button=>{
        button.addEventListener('click', (event)=>{
            hide_tabs()
            let currentTab = document.getElementById("tab-"+event.currentTarget.id)
            currentTab.classList.add('active');
            button.classList.add('selected');
        
        })
    })
    
    function hide_tabs(){
        tabs.forEach((tab)=>{
            tab.classList.remove('active');
        })
        tab_buttons.forEach(button=>{
            button.classList.remove('selected');
        })
    }    
} 
