var EduServices;
(function (EduServices) {
    var Menu;
    (function (Menu) {
        defaultModule.controller("EduServices.Menu.List", ['$scope', '$sce', '$routeParams', '$filter', 'dataContext', List]);
        function List($scope, $sce, $routeParams, $filter, dataContext) {
            var viewModel = new ViewModel();
            viewModel.$sce = $sce;
            viewModel.DataContext = dataContext;
            viewModel.Load();
            $scope["ViewModel"] = viewModel;
        }
        var ViewModel = /** @class */ (function () {
            function ViewModel() {
                this.WebPartParameters = {};
                this.ShowFVS = true;
                this.SearchTerm = "";
            }
            ViewModel.prototype.Load = function () {
                var _this = this;
                this.DataContext.DomainContext.LoadResources(['9e667445-a5cc-ed11-9737-005056a1c260']).then(function (result) { return _this.Resources = result.data; });
                var urlParams = new URLSearchParams(window.location.search);
                var queryCategory = urlParams.get('category');
                var querysubCategory = urlParams.get('subCategory');
                this.FrequentlyUsedServices = [];
                this.DataContext.Controller.GetMenuWebPartDisplayGroupPolicyEntries(true).then(function (result) {
                    _this.Categories = result.RootResults.map(function (item) { return item.Menu; }).filter(function (item) { return item.Parent; }).map(function (item) { return item.Parent; }).distinct();
                    var subCategories = [];
                    _this.Categories.forEach(function (category) {
                        subCategories.pushRange(category.Menus);
                        var sortedMenus = category.Menus.sort(function (a, b) { return (a.SortOrder - b.SortOrder); });
                        sortedMenus[0]['$$IsActive'] = true;
                    });
                    _this.WebParts = result.RootResults.map(function (item) { return item.WebPart; });
                    _this.WebParts.forEach(function (webPart) {
                        _this.WebPartParameters[webPart.ID] = new Parameters(webPart);
                        if (!_this.FrequentlyUsedServices.any(function (fus) { return fus.ID == webPart.ID; }) && _this.WebPartParameters[webPart.ID].IsFrequentlyUsed) {
                            _this.FrequentlyUsedServices.push(webPart); //= this.WebParts.filter(wp => this.WebPartParameters[wp.ID].IsFrequentlyUsed);
                        }
                    });
                    subCategories.forEach(function (category) {
                        if (category.MenuWebPartDisplayGroupPolicyEntries.any(function (wp) { return _this.WebPartParameters[wp.WebPartID].Visibility == "Both"; })) {
                            category['$$Visibility'] = "Both";
                        }
                        else if (category.MenuWebPartDisplayGroupPolicyEntries.any(function (wp) { return _this.WebPartParameters[wp.WebPartID].Visibility == "Mobile"; }) && category.MenuWebPartDisplayGroupPolicyEntries.any(function (wp) { return _this.WebPartParameters[wp.WebPartID].Visibility == "Web"; })) {
                            category['$$Visibility'] = "Both";
                        }
                        else {
                            category['$$Visibility'] = (category.MenuWebPartDisplayGroupPolicyEntries.map(function (wp) { return _this.WebPartParameters[wp.WebPartID].Visibility; })).distinct()[0];
                        }
                        if (category.ID == querysubCategory) {
                            _this.ToggleSubCategory(category);
                        }
                    });
                    _this.Categories.forEach(function (category) {
                        category['$$Expand'] = false;
                        if (category.Menus.any(function (m) { return m['$$Visibility'] == "Both"; })) {
                            category['$$Visibility'] = "Both";
                        }
                        else if (category.Menus.any(function (m) { return m['$$Visibility'] == "Mobile"; }) && category.Menus.any(function (m) { return m['$$Visibility'] == "Web"; })) {
                            category['$$Visibility'] = "Both";
                        }
                        else {
                            category['$$Visibility'] = (category.Menus.map(function (m) { return m["$$Visibility"]; })).distinct()[0];
                        }
                        if (category.ID == queryCategory) {
                            category['$$Expand'] = true;
                        }
                    });
                    var isMobile = /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
                    var mobileCategories = _this.Categories.filter(function (c) { return c['$$Visibility'] == "Both" || c['$$Visibility'] == "Mobile"; });
                    if (isMobile && mobileCategories.length == 1) {
                        _this.Categories.forEach(function (category) {
                            if (category.ID == mobileCategories[0].ID) {
                                category['$$Expand'] = true;
                            }
                        });
                    }
                });
            };
            ViewModel.prototype.ToggleSubCategory = function (subCategory) {
                subCategory.Parent.Menus.forEach(function (m) { return m['$$IsActive'] = false; });
                subCategory['$$IsActive'] = true;
            };
            ViewModel.prototype.ToggleCategory = function (category) {
                this.Categories.filter(function (c) { return c.ID != category.ID; }).forEach(function (m) { return m['$$Expand'] = false; });
                if (category['$$Expand'] == true) {
                    category['$$Expand'] = false;
                }
                else {
                    category['$$Expand'] = true;
                }
            };
            ViewModel.prototype.SearchWebPatrs = function () {
                var _this = this;
                if (this.SearchTerm.length > 0) {
                    this.ShowFVS = false;
                }
                else {
                    this.ShowFVS = true;
                }
                this.SearchResult = this.WebParts.filter(function (wp) { return wp.Title.toLocaleLowerCase().indexOf(_this.SearchTerm.toLowerCase()) > -1; }).take(5);
            };
            return ViewModel;
        }());
        var Parameters = /** @class */ (function () {
            function Parameters(webPart) {
                this.IsAbsolute = webPart.Path.startsWith('http');
                var element = Web.XElement.Parse(webPart.Parameters);
                this.HasServicePage = element.GetChildElementValue('HasServicePage') == 'true';
                this.IsFrequentlyUsed = element.GetChildElementValue('FrequentlyUsed') == 'true';
                this.Visibility = element.GetChildElementValue('Visibility');
                this.IconPath = element.GetChildElementValue('IconPath');
                this.Target = element.GetChildElementValue('OpenInNewTab') == 'true' ? '_blank' : '';
                if (this.IsAbsolute) {
                    this.Path = webPart.Path;
                }
                else {
                    if (this.HasServicePage) {
                        this.Path = 'WebParts/Description/?serviceID=' + webPart.ID;
                    }
                    else {
                        this.Path = webPart.Path;
                    }
                }
            }
            return Parameters;
        }());
    })(Menu = EduServices.Menu || (EduServices.Menu = {}));
})(EduServices || (EduServices = {}));
//# sourceMappingURL=list.js.map