// 日期时间工具函数
export const dateUtils = {
  // 格式化日期
  formatDate(date, format = 'YYYY-MM-DD HH:mm:ss') {
    if (!date) return ''
    
    const d = new Date(date)
    if (isNaN(d.getTime())) return ''
    
    const year = d.getFullYear()
    const month = String(d.getMonth() + 1).padStart(2, '0')
    const day = String(d.getDate()).padStart(2, '0')
    const hours = String(d.getHours()).padStart(2, '0')
    const minutes = String(d.getMinutes()).padStart(2, '0')
    const seconds = String(d.getSeconds()).padStart(2, '0')
    
    return format
      .replace('YYYY', year)
      .replace('MM', month)
      .replace('DD', day)
      .replace('HH', hours)
      .replace('mm', minutes)
      .replace('ss', seconds)
  },
  
  // 相对时间
  timeAgo(date) {
    if (!date) return ''
    
    const now = new Date()
    const target = new Date(date)
    const diff = now - target
    
    const minute = 60 * 1000
    const hour = minute * 60
    const day = hour * 24
    const week = day * 7
    const month = day * 30
    const year = day * 365
    
    if (diff < minute) {
      return '刚刚'
    } else if (diff < hour) {
      return `${Math.floor(diff / minute)}分钟前`
    } else if (diff < day) {
      return `${Math.floor(diff / hour)}小时前`
    } else if (diff < week) {
      return `${Math.floor(diff / day)}天前`
    } else if (diff < month) {
      return `${Math.floor(diff / week)}周前`
    } else if (diff < year) {
      return `${Math.floor(diff / month)}个月前`
    } else {
      return `${Math.floor(diff / year)}年前`
    }
  },
  
  // 获取今天的日期范围
  getTodayRange() {
    const today = new Date()
    const start = new Date(today.getFullYear(), today.getMonth(), today.getDate())
    const end = new Date(today.getFullYear(), today.getMonth(), today.getDate() + 1)
    return [start, end]
  },
  
  // 获取本周的日期范围
  getWeekRange() {
    const today = new Date()
    const dayOfWeek = today.getDay()
    const start = new Date(today)
    start.setDate(today.getDate() - dayOfWeek)
    start.setHours(0, 0, 0, 0)
    
    const end = new Date(start)
    end.setDate(start.getDate() + 7)
    
    return [start, end]
  },
  
  // 获取本月的日期范围
  getMonthRange() {
    const today = new Date()
    const start = new Date(today.getFullYear(), today.getMonth(), 1)
    const end = new Date(today.getFullYear(), today.getMonth() + 1, 1)
    return [start, end]
  }
}

// 文件处理工具函数
export const fileUtils = {
  // 下载文件
  downloadFile(content, filename, type = 'text/plain') {
    const blob = new Blob([content], { type })
    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = filename
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    URL.revokeObjectURL(url)
  },
  
  // 下载JSON文件
  downloadJSON(data, filename) {
    const content = JSON.stringify(data, null, 2)
    this.downloadFile(content, filename, 'application/json')
  },
  
  // 下载Markdown文件
  downloadMarkdown(content, filename) {
    this.downloadFile(content, filename, 'text/markdown')
  },
  
  // 读取文件
  readFile(file) {
    return new Promise((resolve, reject) => {
      const reader = new FileReader()
      reader.onload = (e) => resolve(e.target.result)
      reader.onerror = (e) => reject(e)
      reader.readAsText(file)
    })
  },
  
  // 读取JSON文件
  async readJSONFile(file) {
    try {
      const content = await this.readFile(file)
      return JSON.parse(content)
    } catch (error) {
      throw new Error('JSON文件格式错误')
    }
  },
  
  // 格式化文件大小
  formatFileSize(bytes) {
    if (bytes === 0) return '0 B'
    
    const k = 1024
    const sizes = ['B', 'KB', 'MB', 'GB', 'TB']
    const i = Math.floor(Math.log(bytes) / Math.log(k))
    
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
  },
  
  // 获取文件扩展名
  getFileExtension(filename) {
    return filename.slice((filename.lastIndexOf('.') - 1 >>> 0) + 2)
  },
  
  // 验证文件类型
  validateFileType(file, allowedTypes) {
    const extension = this.getFileExtension(file.name).toLowerCase()
    return allowedTypes.includes(extension)
  }
}

// 字符串处理工具函数
export const stringUtils = {
  // 截断文本
  truncate(text, length = 100, suffix = '...') {
    if (!text || text.length <= length) return text
    return text.substring(0, length) + suffix
  },
  
  // 移除HTML标签
  stripHtml(html) {
    const div = document.createElement('div')
    div.innerHTML = html
    return div.textContent || div.innerText || ''
  },
  
  // 转换为驼峰命名
  toCamelCase(str) {
    return str.replace(/-([a-z])/g, (g) => g[1].toUpperCase())
  },
  
  // 转换为短横线命名
  toKebabCase(str) {
    return str.replace(/([A-Z])/g, '-$1').toLowerCase().replace(/^-/, '')
  },
  
  // 首字母大写
  capitalize(str) {
    if (!str) return ''
    return str.charAt(0).toUpperCase() + str.slice(1)
  },
  
  // 生成随机字符串
  randomString(length = 8) {
    const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    let result = ''
    for (let i = 0; i < length; i++) {
      result += chars.charAt(Math.floor(Math.random() * chars.length))
    }
    return result
  },
  
  // 高亮关键词
  highlightKeywords(text, keywords, className = 'highlight') {
    if (!keywords || !text) return text
    
    const keywordList = keywords.split(/[,，\s]+/).filter(k => k.trim())
    let result = text
    
    keywordList.forEach(keyword => {
      const regex = new RegExp(`(${keyword})`, 'gi')
      result = result.replace(regex, `<span class="${className}">$1</span>`)
    })
    
    return result
  },
  
  // 计算文本相似度
  similarity(str1, str2) {
    if (!str1 || !str2) return 0
    
    const longer = str1.length > str2.length ? str1 : str2
    const shorter = str1.length > str2.length ? str2 : str1
    
    if (longer.length === 0) return 1.0
    
    const distance = this.levenshteinDistance(longer, shorter)
    return (longer.length - distance) / longer.length
  },
  
  // 计算编辑距离
  levenshteinDistance(str1, str2) {
    const matrix = []
    
    for (let i = 0; i <= str2.length; i++) {
      matrix[i] = [i]
    }
    
    for (let j = 0; j <= str1.length; j++) {
      matrix[0][j] = j
    }
    
    for (let i = 1; i <= str2.length; i++) {
      for (let j = 1; j <= str1.length; j++) {
        if (str2.charAt(i - 1) === str1.charAt(j - 1)) {
          matrix[i][j] = matrix[i - 1][j - 1]
        } else {
          matrix[i][j] = Math.min(
            matrix[i - 1][j - 1] + 1,
            matrix[i][j - 1] + 1,
            matrix[i - 1][j] + 1
          )
        }
      }
    }
    
    return matrix[str2.length][str1.length]
  }
}

// 数组处理工具函数
export const arrayUtils = {
  // 数组去重
  unique(arr, key) {
    if (!key) {
      return [...new Set(arr)]
    }
    
    const seen = new Set()
    return arr.filter(item => {
      const value = typeof key === 'function' ? key(item) : item[key]
      if (seen.has(value)) {
        return false
      }
      seen.add(value)
      return true
    })
  },
  
  // 数组分组
  groupBy(arr, key) {
    return arr.reduce((groups, item) => {
      const value = typeof key === 'function' ? key(item) : item[key]
      if (!groups[value]) {
        groups[value] = []
      }
      groups[value].push(item)
      return groups
    }, {})
  },
  
  // 数组排序
  sortBy(arr, key, order = 'asc') {
    return [...arr].sort((a, b) => {
      const valueA = typeof key === 'function' ? key(a) : a[key]
      const valueB = typeof key === 'function' ? key(b) : b[key]
      
      if (valueA < valueB) {
        return order === 'asc' ? -1 : 1
      }
      if (valueA > valueB) {
        return order === 'asc' ? 1 : -1
      }
      return 0
    })
  },
  
  // 数组分页
  paginate(arr, page, pageSize) {
    const start = (page - 1) * pageSize
    const end = start + pageSize
    return {
      data: arr.slice(start, end),
      total: arr.length,
      page,
      pageSize,
      totalPages: Math.ceil(arr.length / pageSize)
    }
  },
  
  // 数组搜索
  search(arr, query, fields) {
    if (!query) return arr
    
    const searchQuery = query.toLowerCase()
    
    return arr.filter(item => {
      if (typeof item === 'string') {
        return item.toLowerCase().includes(searchQuery)
      }
      
      if (fields) {
        return fields.some(field => {
          const value = typeof field === 'function' ? field(item) : item[field]
          return value && value.toString().toLowerCase().includes(searchQuery)
        })
      }
      
      return Object.values(item).some(value => 
        value && value.toString().toLowerCase().includes(searchQuery)
      )
    })
  }
}

// 对象处理工具函数
export const objectUtils = {
  // 深拷贝
  deepClone(obj) {
    if (obj === null || typeof obj !== 'object') return obj
    if (obj instanceof Date) return new Date(obj.getTime())
    if (obj instanceof Array) return obj.map(item => this.deepClone(item))
    if (typeof obj === 'object') {
      const clonedObj = {}
      for (const key in obj) {
        if (obj.hasOwnProperty(key)) {
          clonedObj[key] = this.deepClone(obj[key])
        }
      }
      return clonedObj
    }
  },
  
  // 深度合并
  deepMerge(target, source) {
    const result = { ...target }
    
    for (const key in source) {
      if (source.hasOwnProperty(key)) {
        if (source[key] && typeof source[key] === 'object' && !Array.isArray(source[key])) {
          result[key] = this.deepMerge(result[key] || {}, source[key])
        } else {
          result[key] = source[key]
        }
      }
    }
    
    return result
  },
  
  // 获取嵌套属性值
  get(obj, path, defaultValue) {
    const keys = path.split('.')
    let result = obj
    
    for (const key of keys) {
      if (result === null || result === undefined) {
        return defaultValue
      }
      result = result[key]
    }
    
    return result !== undefined ? result : defaultValue
  },
  
  // 设置嵌套属性值
  set(obj, path, value) {
    const keys = path.split('.')
    let current = obj
    
    for (let i = 0; i < keys.length - 1; i++) {
      const key = keys[i]
      if (!(key in current) || typeof current[key] !== 'object') {
        current[key] = {}
      }
      current = current[key]
    }
    
    current[keys[keys.length - 1]] = value
    return obj
  },
  
  // 删除空值
  removeEmpty(obj) {
    const result = {}
    
    for (const key in obj) {
      if (obj.hasOwnProperty(key)) {
        const value = obj[key]
        if (value !== null && value !== undefined && value !== '') {
          if (typeof value === 'object' && !Array.isArray(value)) {
            const cleaned = this.removeEmpty(value)
            if (Object.keys(cleaned).length > 0) {
              result[key] = cleaned
            }
          } else {
            result[key] = value
          }
        }
      }
    }
    
    return result
  }
}

// 验证工具函数
export const validationUtils = {
  // 验证邮箱
  isEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    return regex.test(email)
  },
  
  // 验证手机号
  isPhone(phone) {
    const regex = /^1[3-9]\d{9}$/
    return regex.test(phone)
  },
  
  // 验证URL
  isUrl(url) {
    try {
      new URL(url)
      return true
    } catch {
      return false
    }
  },
  
  // 验证身份证号
  isIdCard(idCard) {
    const regex = /(^\d{15}$)|(^\d{18}$)|(^\d{17}(\d|X|x)$)/
    return regex.test(idCard)
  },
  
  // 验证密码强度
  checkPasswordStrength(password) {
    let score = 0
    const checks = {
      length: password.length >= 8,
      lowercase: /[a-z]/.test(password),
      uppercase: /[A-Z]/.test(password),
      number: /\d/.test(password),
      special: /[!@#$%^&*(),.?":{}|<>]/.test(password)
    }
    
    Object.values(checks).forEach(check => {
      if (check) score++
    })
    
    let strength = 'weak'
    if (score >= 4) strength = 'strong'
    else if (score >= 3) strength = 'medium'
    
    return {
      score,
      strength,
      checks
    }
  }
}

// 本地存储工具函数
export const storageUtils = {
  // 设置localStorage
  setLocal(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value))
    } catch (error) {
      console.error('Failed to set localStorage:', error)
    }
  },
  
  // 获取localStorage
  getLocal(key, defaultValue = null) {
    try {
      const value = localStorage.getItem(key)
      return value ? JSON.parse(value) : defaultValue
    } catch (error) {
      console.error('Failed to get localStorage:', error)
      return defaultValue
    }
  },
  
  // 删除localStorage
  removeLocal(key) {
    try {
      localStorage.removeItem(key)
    } catch (error) {
      console.error('Failed to remove localStorage:', error)
    }
  },
  
  // 清空localStorage
  clearLocal() {
    try {
      localStorage.clear()
    } catch (error) {
      console.error('Failed to clear localStorage:', error)
    }
  },
  
  // 设置sessionStorage
  setSession(key, value) {
    try {
      sessionStorage.setItem(key, JSON.stringify(value))
    } catch (error) {
      console.error('Failed to set sessionStorage:', error)
    }
  },
  
  // 获取sessionStorage
  getSession(key, defaultValue = null) {
    try {
      const value = sessionStorage.getItem(key)
      return value ? JSON.parse(value) : defaultValue
    } catch (error) {
      console.error('Failed to get sessionStorage:', error)
      return defaultValue
    }
  }
}

// 防抖和节流
export const throttleUtils = {
  // 防抖
  debounce(func, wait, immediate = false) {
    let timeout
    return function executedFunction(...args) {
      const later = () => {
        timeout = null
        if (!immediate) func(...args)
      }
      const callNow = immediate && !timeout
      clearTimeout(timeout)
      timeout = setTimeout(later, wait)
      if (callNow) func(...args)
    }
  },
  
  // 节流
  throttle(func, limit) {
    let inThrottle
    return function executedFunction(...args) {
      if (!inThrottle) {
        func.apply(this, args)
        inThrottle = true
        setTimeout(() => inThrottle = false, limit)
      }
    }
  }
}

// 导出所有工具函数
export default {
  dateUtils,
  fileUtils,
  stringUtils,
  arrayUtils,
  objectUtils,
  validationUtils,
  storageUtils,
  throttleUtils
}