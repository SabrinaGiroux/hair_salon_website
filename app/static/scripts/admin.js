export function setupTabs() {
    let tabs = document.querySelectorAll('.tab')
    let tab_buttons = document.querySelectorAll(".tab-button")
    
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
