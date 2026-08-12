axios.defaults.baseURL = "http://localhost:8080/";
nginx_url = "http://127.0.0.1:8081/upload/";
baseurl = "http://localhost:8080/";
//判断是否登录
var admin = sessionStorage.admin?JSON.parse(sessionStorage.admin):null;
if(location.toString().indexOf("login")==-1 && !admin){
	top.location = "login.html";
}