from django.shortcuts import render, redirect , get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .forms import PostForm 
from .models import Post, Category, Tag, Comment
from django.contrib import messages
from django.utils import timezone
from django.urls import reverse
# Create your views here.
def home(request):
    return render(request, 'home.html')



@login_required
def CreatePostView(request):
    if not request.user.groups.filter(name='Writer').exists():
        return redirect('home')  

    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            if not post.published_at:
                post.published_at = timezone.now()
            post.save()
            form.save_m2m()

            # Add a success message
            messages.success(request, f'Post "{post.title}" has been created successfully!')

            # Redirect to post detail page
            return redirect('post_detail', post_id=post.id)
    else:
        form = PostForm()

    return render(request, 'create_post.html', {'form': form})



def PostListView(request):
    posts = Post.objects.all().order_by('-published_at')
    paginator = Paginator(posts, 10)  # 10 posts per page
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    return render(request, 'post_list.html', {'posts': posts})


def PostDetailView(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'post_detail.html', {'post': post})


@login_required
def UpdatePostView(request, post_id):
    # Fetch the post to update
    post = get_object_or_404(Post, id=post_id)

    # Permission check: only author can edit
    if request.user != post.author:
        messages.error(request, 'You do not have permission to edit this post.')
        return redirect('post_list') 

    if request.method == 'POST':
        # Bind the form to the POST data and the instance to update
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()  # Save changes to DB
            messages.success(request, f'Post "{post.title}" has been updated successfully!')
        return redirect(f"{reverse('post_list')}?page={page}")
    else:
        # Initial GET request → show form pre-filled with post data
        form = PostForm(instance=post)

    return render(request, 'update_post.html', {'form': form, 'post': post})

@login_required
def DeletePostView(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # Only the author can delete
    if request.user != post.author:
        messages.error(request, 'You do not have permission to delete this post.')
        return redirect('post_list')
    
    post_title = post.title
    page = request.GET.get('page', 1)

    if request.method == 'POST':
        post.delete()
        messages.success(request, f'Post "{post_title}" has been deleted successfully!')
        return redirect(f"{reverse('post_list')}?page={page}")

    return render(request, 'delete_post_confirm.html', {'post': post, 'page': page})
