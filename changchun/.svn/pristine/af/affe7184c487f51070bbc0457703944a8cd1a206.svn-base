import request from '@/utils/request'

export function login(data) {
	// console.log(JSON.stringify(data))
	// console.log(req)
	return request({
		url: 'User/UserLogin',
		method: 'post',
		data: data
	})
}

export function getInfo(token) {
	console.log(token)
	return request({
		url: '/vue-element-admin/user/info',
		method: 'get',
		params: {
			token
		}
	})
}

export function logout() {
	return request({
		url: '/vue-element-admin/user/logout',
		method: 'post'
	})
}
