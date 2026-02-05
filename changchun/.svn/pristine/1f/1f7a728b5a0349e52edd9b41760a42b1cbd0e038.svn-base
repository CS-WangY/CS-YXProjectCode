import axios from 'axios'
import {
	MessageBox,
	Message
} from 'element-ui'
import store from '@/store'
import {
	getToken
} from '@/utils/auth'

// 解决后端跨域获取不到cookie问题
axios.defaults.withCredentials = true
axios.defaults.headers['Content-Type'] = 'application/json'


// create an axios instance
const service = axios.create({
	baseURL: process.env.VUE_APP_BASE_API, // url = base url + request url
	// withCredentials: true, // send cookies when cross-domain requests
	timeout: 5000, // request timeout
	withCredentials: false, //是否允许跨域携带信息
})

// request interceptor
service.interceptors.request.use(
	config => {
		// do something before request is sent
		if (store.getters.token) {
			// let each request carry token
			// ['X-Token'] is a custom headers key
			// please modify it according to the actual situation
			config.headers['X-Token'] = getToken()
		}
		console.log('config', JSON.stringify(config))
		return config
	},
	error => {
		// do something with request error
		console.log("error", error) // for debug
		return Promise.reject(error)
	}
)

// response interceptor
service.interceptors.response.use(
	/**
	 * If you want to get http information such as headers or status
	 * Please return  response => response
	 */

	/**
	 * Determine the request status by custom code
	 * Here is just an example
	 * You can also judge the status by HTTP Status Code
	 */

	response => {
		const res = response.data
		console.log('res',JSON.stringify(response))
		// if the custom code is not 20000, it is judged as an error.
		if (response.status == 200) {
			if (res.Status == 1) {
				return res.Data
			} else {
				 this.$message.error(res.Data);
				 return Promise.reject(res.Data)
			}
		} else {
			MessageBox.confirm('网络错误，请求失败！', '系统提示', {
				confirmButtonText: '确认',
				type: 'warning'
			}).then(() => {
			})
			return Promise.reject(()=>{})
		}
	},
	error => {
		console.log('err',JSON.stringify(error)) // for debug
		Message({
			message: error.message,
			type: 'error',
			duration: 5 * 1000
		})
		return Promise.reject(error)
	}
)

export default service
