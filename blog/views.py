from django.shortcuts import render, redirect , get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .forms import PostForm 
from .models import Post, Category, Tag, Comment
# Create your views here.
def home(request):
    return render(request, 'home.html')



@login_required
def CreatePostView(request):
    # Only writers can create posts
    if not request.user.groups.filter(name='Writer').exists():
        return redirect('home')  

    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)  # do not save to DB yet
            post.author = request.user      # assign current user as author
            post.save()
            form.save_m2m()
            return redirect('post_list')

    else:
        form = PostForm()

    return render(request, 'create_post.html', {'form': form})


def PostListView(request):
    # View to list all posts
    posts = Post.objects.all().order_by('-published_at')
    paginator = Paginator(posts, 10)  # Show 10 posts per page
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    return render(request, 'post_list.html', {'posts': posts})


@login_required
def UpdatePostView(request, post_id):
    # Fetch the post to update
    post = get_object_or_404(Post, id=post_id)

    # Permission check: only author can edit
    if request.user != post.author:
        return redirect('post_list') 
    
    page = request.GET.get('page', 1)

    if request.method == 'POST':
        # Bind the form to the POST data and the instance to update
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()  # Save changes to DB
            return redirect(f'post_list?page={page}')  # Redirect to post list or detail
    else:
        # Initial GET request → show form pre-filled with post data
        form = PostForm(instance=post)

    return render(request, 'update_post.html', {'form': form, 'post': post, 'page': page})

@login_required
def DeletePostView(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # Only the author can delete
    if request.user != post.author:
        return redirect('post_list')
    page = request.GET.get('page', 1)

    if request.method == 'POST':
        post.delete()
        return redirect(f'post_list?page={page}')

    return render(request, 'delete_post_confirm.html', {'post': post, 'page': page})
