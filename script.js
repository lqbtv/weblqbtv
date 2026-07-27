document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("action-btn");
    const message = document.getElementById("status-message");

    button.addEventListener("click", () => {
        message.textContent = "Hệ thống hoạt động tốt! JavaScript đã được tải thành công.";
    });
});
